from types import SimpleNamespace
from collections.abc import Callable
import numpy as np
from numpy.random import Generator
from copy import deepcopy
import src.config as config

def extended_signal(cfg: SimpleNamespace,
                    siganl_func: Callable) -> np.ndarray:
    """
    Генрация детерменированного сигнала (lorentz/sinus) c запасом отсчётов по краям

    На вход пеоедается функция для генрации сигнала (lorentz/sinus) 
    Возвращает функцию с запасом по отсчётамj
    """
    
    cfg = deepcopy(cfg)
    max_tau = cfg.R / cfg.c
    extra_samples = int(max_tau // cfg.dt)
    cfg.N = cfg.N + 2 * extra_samples
    cfg = config.update_sns(cfg)

    return siganl_func(cfg)

def shift_signal(cfg: SimpleNamespace,
                 extended_signal: np.ndarray,
                 delay: float) -> np.ndarray:
    """
    Функция сдвигает сигнал во времени
    
    На вход пердается extended_signal с запасом отсчётов 
    Задержка переводится в количество целых отсчётов
    Возвращает сигнал на отсчётах окна наблюдения
    """
    
    delay_samples = delay // cfg.dt # Задеркжка в отсчётах
    window_size = cfg.N_ - 1 

    x1 = delay_samples - delay
    x2 = x1 + window_size
    return extended_signal[x1:x2] # Берем срез по индексам длиною окна наблюдения



def lorenth(cfg: SimpleNamespace) -> np.ndarray:
    """Расчёт импульса Лоренца по заданным параметрам."""
    tau = cfg.duration_pulse
    return cfg.p_max * (
        tau**2
        / (tau**2 + (cfg.time_vector - cfg.center_pulse*cfg.dt) ** 2)
    )

def sinus(cfg: SimpleNamespace) -> np.ndarray:
    """Расчёт гармонического сигнала в каждый момент в2ремени."""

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