from copy import copy
from types import SimpleNamespace

import numpy as np
import src.signals as signals


def gamma_array(sensor_amount: int) -> np.ndarray:
    """Расчёт углов датчиков относительно оси x по их количеству."""
    return (2 * np.pi / sensor_amount) * np.arange(sensor_amount)


def tau_array(cfg: SimpleNamespace) -> np.ndarray:
    """Расчёт задержек относительно каждого датчика."""
    if cfg.M != 1:
        return (cfg.R / cfg.c) * np.cos(
        cfg.target_phi - gamma_array(cfg.M)
    )
    return np.array([0])


def avp_signals(p_t: np.ndarray, configs: SimpleNamespace, energy_signal: float) -> dict:
    """Расчёт значений каналов y0, y1, y2 для АВП."""

    child_seeds = configs.main_rng.bit_generator.seed_seq.spawn(4)
    rngs = [np.random.default_rng(child_seeds[idx]) for idx in range(4)]

    s_t = p_t + signals.noise(configs, rngs[0], energy_signal, configs.signal_snr)
    
    y0 = s_t + signals.noise(configs, rngs[1], energy_signal, configs.snr_pressure)  # Размер 1 x N.
    y1 = s_t * np.cos(configs.target_phi) + signals.noise(
        configs, rngs[2], energy_signal, configs.snr_speed)
    y2 = s_t * np.sin(configs.target_phi) + signals.noise(
        configs, rngs[3], energy_signal, configs.snr_speed)

    return {"y0": y0, "y1": y1, "y2": y2}


def channel_matrix(
    configuration: SimpleNamespace,
    tau_array: np.ndarray,
    signal_func) -> np.ndarray:
    """Матрица 3M x N для трёх каналов каждого датчика АВП."""

    configuration_copy = copy(configuration)
    channel_matrix = np.zeros(
        (3 * configuration_copy.M, configuration_copy.N), dtype=complex)  # Создаём нулевую матрицу размера 3M x N.
    for idx, tau in enumerate(tau_array):
        """Сдвигаем временной вектор на задержку текущего датчика."""

        configuration_copy.time_vector = configuration.time_vector - tau
        p_t = signal_func(configuration_copy)
        energy_signal = signals.calculate_energy(p_t, configuration_copy.time_vector)
        signals_avp = avp_signals(p_t, configuration_copy, energy_signal)

        sensor_matrix = np.vstack(
            (signals_avp["y0"], signals_avp["y1"], signals_avp["y2"])
        )
        channel_matrix[idx * 3 : idx * 3 + 3] = sensor_matrix

    return channel_matrix


def covariation_matrix(matrix: np.ndarray, N: int) -> np.ndarray:
    """Расчёт ковариационной матрицы для комплексных и вещественных данных."""
    return (matrix @ matrix.conj().T) / N
