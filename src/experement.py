"""Статистика экспериментов"""

from collections.abc import Callable
from types import SimpleNamespace

import numpy as np
import src.config as config
import src.model as model


def estimate_athimut(source_vector: np.ndarray, pseudospectrum: np.ndarray) -> float:
    """Определяем угол по максимум аргумента бартлета"""
    return source_vector[np.argmax(pseudospectrum)]


def single_est(configuration: SimpleNamespace,
                steering_matrix: np.ndarray,
                pseudospectrum_func: Callable,
                signal_func: Callable) -> float:
    
    """Расчёт оценки по одной реализации шума."""

    taus = model.tau_array(configuration)
    channel_matrix = model.channel_matrix(
        configuration=configuration, tau_array=taus, signal_func=signal_func
    )

    W = model.covariation_matrix(channel_matrix, configuration.N)
    Energy_values = pseudospectrum_func(W, steering_matrix)
    est = estimate_athimut(configuration.source_vector, Energy_values)
    return est

def averge_est(configuration: SimpleNamespace,
                steering_matrix: np.ndarray,
                pseudospectrum_func: Callable,
                signal_func: Callable) -> float:
    
    """Рассчёт оценки азимута прихода для одного АВП (M = 1) по усреднению независимых наблюдений """
    from collections import defaultdict
    coordinates = defaultdict(float)

    for _ in range(configuration.single_sensor_count):

        est = single_est(configuration,
                                   steering_matrix,
                                   pseudospectrum_func,
                                   signal_func)
        coordinates["x"] += np.cos(est)
        coordinates["y"] += np.sin(est)
        
    result = np.atan2(coordinates["y"], coordinates["x"])
        
    return result



def single_error(est, target_phi):
    """Расчёт ошибки оценки по одной реализации шума."""
    return (est - target_phi + np.pi) % (2 * np.pi) - np.pi


def list_errors(
    configuration: SimpleNamespace,
    pseudospectrum_func: Callable,
    signal_func: Callable,
    steering_func: Callable) -> list:
    """Формирование списка ошибок для каждой реализации шума.
    Предусмотрена работа для М = 1 датчиков"""

    steering_matrix = steering_func(configuration)
    # Если M = 1, то используем отдельную функцию для случая М = 1
    est_func = single_est if configuration.M > 1 else averge_est

    return [
        single_error(
            est_func(
                configuration,
                steering_matrix,
                pseudospectrum_func,
                signal_func,
            ),
            configuration.target_phi,
        )
        for _ in range(configuration.realisation_count)
    ]


def calculate_variance(list_errors: list) -> float:
    """Считаем дисперсию по списку ошибок"""
    return np.var(list_errors, ddof=1)

def calculate_sd(list_errors: list) -> float:

    return np.sqrt(calculate_variance(list_errors))


def stat_vs_params(
    configuration: SimpleNamespace,  # Вссе необходимые переменные
    pseudospectrum_func: Callable,
    signal_func: Callable,
    steering_func: Callable,
    parametr_name: str,
    parametr_values: np.ndarray | list,
    stat_func: Callable = calculate_variance,
    is_CRN: bool = True,
    is_random_start: bool = False,
):
    """Расчёт статистики ошибки для набора значений параметра моделирования."""
    from copy import deepcopy
    if parametr_name not in ("M", "snr", "R", "f0", "target_phi", "duration_pulse", "dphi", "N","single_sensor_count"):
        raise KeyError(f"Prametr {parametr_name} is not deferent ")
    result = []

    # Блок для IS RANDOM START
    new_config = (
        config.shake_rng(configuration)
        if is_random_start is True
        else deepcopy(configuration)
    )
    
    for value in parametr_values:

        if is_CRN is True:
            new_config = config.restart_rng(new_config)

        if not hasattr(new_config, parametr_name): # Проверка атрибута
            raise KeyError(f"Неизвестный параметр {parametr_name}")
        

        setattr(new_config, parametr_name, value) # Замена атрибуута
        new_config = config.update_sns(new_config)

        lst = list_errors(
            new_config,
            pseudospectrum_func,
            signal_func,
            steering_func,
        )
        result.append(stat_func(lst))
    return result
