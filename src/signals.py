from types import SimpleNamespace

import numpy as np
from numpy.random import Generator

def select_range(signal: np.ndarray,
                 start_idx: int,
                 end_idx: int):
    return signal[start_idx,end_idx]


def shift_signal(signal_all: np.array,
                 cfg: SimpleNamespace,
                 shift: float):
    """На вход пердается сгененрированный сигнал с запасом отсчётов
    Задержка переводится в количество целых отсчётов"""
    
    samples_count = shift // cfg.dt # Задеркжка в отсчётах
    last_idx = len(cfg.time_vector) - 1

    return signal_all[samples_count: last_idx + samples_count]



def lorenth(cfg: SimpleNamespace) -> np.ndarray:
    """Расчёт импульса Лоренца по заданным параметрам."""
    tau = cfg.duration_pulse
    return cfg.p_max * (
        tau**2
        / (tau**2 + (cfg.time_vector - cfg.center_pulse) ** 2)
    )

def sinus(cfg: SimpleNamespace) -> np.ndarray:
    """Расчёт гармонического сигнала в каждый момент времени."""

    return cfg.A * np.sin(
        cfg.time_vector * (2 * np.pi * cfg.f0)
    )

def calculate_energy(signal: np.ndarray, time_vector: np.ndarray):
    """Расчёт энергии сигнала на интервале наблюдения от 0 до T."""
    return np.trapezoid(y=np.abs(signal) ** 2, x=time_vector)



def noise(cfg: SimpleNamespace, 
          rng: Generator, 
          signal_energy: float,
          snr: float,
          N = None) -> np.ndarray:
    """Генерация аддитивного белого гауссовского шума с нулевым средним."""
    
    sigma = noise_level(signal_energy, snr, cfg.duration_all)
    if N is None:
        N = cfg.N
    return rng.normal(loc=0, scale=sigma, size=N)


def noise_level(signal_energy: np.ndarray, snr: float, total_duration: np.ndarray):
    """Расчёт СКО шума из отношения энергии сигнала к средней энергии шума."""
    if snr == np.inf:
        return 0
    if snr == 0:
        raise ValueError(f"")
    return np.sqrt(signal_energy / (total_duration * snr))