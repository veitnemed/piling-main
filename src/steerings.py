from copy import copy
from types import SimpleNamespace

import numpy as np
import src.model as model

def complex_steering_vector(
    phi: float, tau_array: np.ndarray, f0: float, M: int
) -> np.ndarray:
    "Рассчет комплексного стиринг-вектора"
    
    return np.array(
        [
            x
            for i in range(M)
            for x in np.array([1, np.cos(phi), np.sin(phi)])
            * np.exp(-2j * np.pi * f0 * tau_array[i])
        ]
    ).T


def complex_steering_matrix(configs: SimpleNamespace) -> np.ndarray:
    """Рассчёт матрицы стиринг-векторов"""
    res = []

    for phi in configs.source_vector:
        config_copy = copy(configs)
        config_copy.target_phi = phi
        taus = model.tau_array(config_copy)
        res.append(complex_steering_vector(phi, taus, configs.f0, configs.M))
    return np.array(res)


def approx_steering_vector(phi: float, M: int) -> np.ndarray:
    """Направляющий вектор"""
    return np.array([1, np.cos(phi), np.sin(phi)] * M).T


def approx_steering_matrix(configuration: SimpleNamespace):
    """Рассчёт матрицы направляющих векторов"""
    return np.array(
        [
            approx_steering_vector(phi, configuration.M)
            for phi in configuration.source_vector
        ]
    )
