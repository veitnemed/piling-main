"""Статистика экспериментов"""

from collections.abc import Callable
from types import SimpleNamespace

import numpy as np
import src.config as config
import src.model as model


def estimate_athimut(phi_grid: np.ndarray, pseudospectrum: np.ndarray) -> float:
    """Определяем угол по максимум аргумента бартлета"""
    return phi_grid[np.argmax(pseudospectrum)]


def single_est(cfg: SimpleNamespace,
                steering_matrix: np.ndarray,
                pseudospectrum_func: Callable,
                signal_func: Callable) -> float:
    
    """Расчёт оценки по одной реализации шума."""

    taus = model.tau_array(cfg)
    channel_matrix = model.channel_matrix(
        cfg=cfg, delays=taus, signal_func=signal_func
    )

    W = model.covariation_matrix(channel_matrix, cfg.N)
    Energy_values = pseudospectrum_func(W, steering_matrix)
    est = estimate_athimut(cfg.source_vector, Energy_values)
    return est

def averge_est(cfg: SimpleNamespace,
                steering_matrix: np.ndarray,
                pseudospectrum_func: Callable,
                signal_func: Callable) -> float:
    
    """Рассчёт оценки азимута прихода для одного АВП (M = 1) по усреднению независимых наблюдений """
    from collections import defaultdict
    coordinates = defaultdict(float)

    for _ in range(cfg.single_sensor_count):

        est = single_est(cfg,
                                   steering_matrix,
                                   pseudospectrum_func,
                                   signal_func)
        coordinates["x"] += np.cos(est)
        coordinates["y"] += np.sin(est)
        
    result = np.atan2(coordinates["y"], coordinates["x"])
        
    return result



def single_error(estimated_phi, target_phi):
    """Расчёт ошибки оценки по одной реализации шума."""
    return (estimated_phi - target_phi + np.pi) % (2 * np.pi) - np.pi


def list_errors(
    cfg: SimpleNamespace,
    pseudospectrum_func: Callable,
    signal_func: Callable,
    steering_func: Callable) -> list:
    """Формирование списка ошибок для каждой реализации шума.
    Предусмотрена работа для М = 1 датчиков"""

    steering_matrix = steering_func(cfg)
    # Если M = 1, то используем отдельную функцию для случая М = 1
    est_func = single_est if cfg.M > 1 else averge_est

    return [
        single_error(
            est_func(
                cfg,
                steering_matrix,
                pseudospectrum_func,
                signal_func,
            ),
            cfg.target_phi,
        )
        for _ in range(cfg.realisation_count)
    ]


def calculate_variance(errors: list) -> float:
    """Считаем дисперсию по списку ошибок"""
    return np.var(errors, ddof=1)

def calculate_sd(errors: list) -> float:

    return np.sqrt(calculate_variance(errors))


def stat_vs_params(
    cfg: SimpleNamespace,  # Вссе необходимые переменные
    pseudospectrum_func: Callable,
    signal_func: Callable,
    steering_func: Callable,
    param_name: str,
    param_values: np.ndarray | list,
    stat_func: Callable = calculate_variance,
    use_crn: bool = True,
    randomize_seed: bool = False,
):
    """Расчёт статистики ошибки для набора значений параметра моделирования."""
    from copy import deepcopy
    if param_name not in ("M", "snr", "R", "f0", "target_phi", "duration_pulse", "dphi", "N","single_sensor_count"):
        raise KeyError(f"Prametr {param_name} is not deferent ")
    result = []

    # Блок для IS RANDOM START
    new_config = (
        config.shake_rng(cfg)
        if randomize_seed is True
        else deepcopy(cfg)
    )
    
    for value in param_values:

        if use_crn is True:
            new_config = config.restart_rng(new_config)

        if not hasattr(new_config, param_name): # Проверка атрибута
            raise KeyError(f"Неизвестный параметр {param_name}")
        

        setattr(new_config, param_name, value) # Замена атрибуута
        new_config = config.update_sns(new_config)

        lst = list_errors(
            new_config,
            pseudospectrum_func,
            signal_func,
            steering_func,
        )
        result.append(stat_func(lst))
    return result
