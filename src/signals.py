from types import SimpleNamespace

import numpy as np
from numpy.random import Generator


def lorenth(configuration: SimpleNamespace) -> np.ndarray:
    """Расчёт импульса Лоренца по заданным параметрам."""
    tau = configuration.duration_pulse
    return configuration.p_max * (
        tau**2
        / (tau**2 + (configuration.time_vector - configuration.center_pulse) ** 2)
    )

def sinus(configuration: SimpleNamespace) -> np.ndarray:
    """Расчёт гармонического сигнала в каждый момент времени."""

    return configuration.A * np.sin(
        configuration.time_vector * (2 * np.pi * configuration.f0)
    )

def calculate_energy(signal: np.ndarray, time_vector: np.ndarray):
    """Расчёт энергии сигнала на интервале наблюдения от 0 до T."""
    return np.trapezoid(y=np.abs(signal) ** 2, x=time_vector)



def noise(configs: SimpleNamespace, 
          rng: Generator, 
          energy_signal: float,
          snr: float) -> np.ndarray:
    """Генерация аддитивного белого гауссовского шума с нулевым средним."""
    sigma = noise_level(energy_signal, snr, configs.duration_all)
    return rng.normal(loc=0, scale=sigma, size=configs.N)


def noise_level(energy_signal: np.ndarray, snr: float, duration_all: np.ndarray):
    """Расчёт СКО шума из отношения энергии сигнала к средней энергии шума."""
    if snr == np.inf:
        return 0
    if snr == 0:
        raise ValueError(f"")
    return np.sqrt(energy_signal / (duration_all * snr))