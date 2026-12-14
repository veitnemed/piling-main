import src.config as config
import src.plotting as ploting
import src.experement as experement
import src.pseudospectrum as pseudospectrum
import src.signals as signals
import src.steerings as steerings
import numpy as np



def test_calculate_mean_athimus():
    """Проверка, что усреднениие по 50 реализациям дает меньшую ошибку оценки для M = 1
    Тест может быть ненадёжен емли конфигурация содержит ошибку, например, 
    если нет полезного сигнала только случайный процесс"""

    cfg = config.init_rng(None)
    cfg.M = 1
    cfg.snr = 10000
    cfg.single_sensor_count = 50
    result = []
    for phi in ( np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4, -np.pi/4):
        cfg.target_phi = phi
    
        averge = experement.averge_est(configuration=cfg,
                                   steering_matrix=steerings.complex_steering_matrix(cfg),
                                   pseudospectrum_func=pseudospectrum.exact_bartlett,
                                   signal_func=signals.sinus)

        result.append(experement.single_error(averge,phi) < 1e-3)

    assert all(result)