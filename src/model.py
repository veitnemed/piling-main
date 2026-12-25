from copy import copy
from types import SimpleNamespace

import numpy as np
import src.signals as signals


def gamma_array(M: int) -> np.ndarray:
    """Расчёт углов датчиков относительно оси x по их количеству."""
    return (2 * np.pi / M) * np.arange(M)


def tau_array(cfg: SimpleNamespace, is_round: bool = False) -> np.ndarray:
    """Расчёт задержек относительно каждого датчика."""
    taus = (cfg.R / cfg.c) * np.cos(cfg.target_phi - gamma_array(cfg.M))
    
    if cfg.M != 1:
        if is_round is True:
            taus_round = [round(t*(1 / cfg.dt), 0) / (1 / cfg.dt) for t in taus]
            return taus_round
        return taus
    return np.array([0])


def avp_signals(signal: np.ndarray, cfg: SimpleNamespace, signal_energy: float) -> dict:
    """Расчёт значений каналов y0, y1, y2 для АВП."""

    child_seeds = cfg.rng.bit_generator.seed_seq.spawn(4)
    rngs = [np.random.default_rng(child_seeds[idx]) for idx in range(4)]

    s_t = signal + signals.noise(cfg, rngs[0], signal_energy, cfg.signal_snr)
    
    y0 = s_t + signals.noise(cfg, rngs[1], signal_energy, cfg.snr_pressure)  # Размер 1 x N.
    y1 = s_t * np.cos(cfg.target_phi) + signals.noise(
        cfg, rngs[2], signal_energy, cfg.snr_speed)
    y2 = s_t * np.sin(cfg.target_phi) + signals.noise(
        cfg, rngs[3], signal_energy, cfg.snr_speed)

    return {"y0": y0, "y1": y1, "y2": y2}


def channel_matrix(
    cfg: SimpleNamespace,
    delays: np.ndarray,
    signal_func) -> np.ndarray:
    """Матрица 3M x N для трёх каналов каждого датчика АВП."""

    configuration_copy = copy(cfg)
    channel_matrix = np.zeros(
        (3 * configuration_copy.M, configuration_copy.N), dtype=complex)  # Создаём нулевую матрицу размера 3M x N.
    for idx, tau in enumerate(delays):
        """Сдвигаем временной вектор на задержку текущего датчика."""

        configuration_copy.time_vector = cfg.time_vector - tau
        p_t = signal_func(configuration_copy)
        energy_signal = signals.calculate_energy(p_t, configuration_copy.time_vector)
        signals_avp = avp_signals(p_t, configuration_copy, energy_signal)

        sensor_matrix = np.vstack(
            (signals_avp["y0"], signals_avp["y1"], signals_avp["y2"])
        )
        channel_matrix[idx * 3 : idx * 3 + 3] = sensor_matrix

    return channel_matrix


def covariation_matrix(channel_matrix: np.ndarray, N: int) -> np.ndarray:
    """Расчёт ковариационной матрицы для комплексных и вещественных данных."""
    return (channel_matrix @ channel_matrix.conj().T) / N
