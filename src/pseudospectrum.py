import numpy as np

def exact_bartlett(W: np.ndarray, steering_matrix: np.ndarray) -> list:
    """Расчёт энергетического спектра Бартлетта с комплексным вектором."""
    return np.sum(
        (np.conj(steering_matrix) @ W) * steering_matrix, axis=1
    )


def excact_capon(W: np.ndarray, steering_matrix: np.ndarray) -> list:
    """Расчёт энергетического спектра Кейпона с комплексным вектором."""
    W_inv = np.linalg.pinv(W)

    return 1 / (
        np.sum((np.conj(steering_matrix) @ W_inv) * steering_matrix, axis=1)
    )


def approx_capon(W: np.ndarray, steering_matrix: np.ndarray) -> list:
    """Расчёт энергетического спектра Кейпона."""
    W_inv = np.linalg.inv(W)

    return 1 / (np.sum((steering_matrix @ W_inv) * steering_matrix, axis=1))


def approx_bartlett(W: np.ndarray, steering_matrix: np.ndarray) -> list:
    """Расчёт энергетического спектра Бартлетта."""
    return np.sum((steering_matrix @ W) * steering_matrix, axis=1)
