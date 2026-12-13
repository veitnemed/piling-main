import src.config as config
import src.plotting as ploting
import src.experement as experement
import src.pseudospectrum as pseudospectrum
import src.signals as signals
import src.steerings as steerings
import numpy as np

def test_average_est():
    """Проверка, что усреднениие по 50 реализациям дает меньшую ошибку оценки для M = 1
    Тест может быть ненадёжен емли конфигурация содержит ошибку, например, 
    если нет полезного сигнала только случайный процесс"""
    
    cfg = config.init_rng()
    cfg.M = 1
    cfg.target_phi = np.pi / 4
    cfg.single_sensor_count = 50
    single = experement.single_est(configuration=cfg,
                                   steering_matrix=steerings.complex_steering_matrix(cfg),
                                   pseudospectrum_func=pseudospectrum.exact_bartlett,
                                   signal_func=signals.sinus)
    
    averge = experement.averge_est(configuration=cfg,
                                   steering_matrix=steerings.complex_steering_matrix(cfg),
                                   pseudospectrum_func=pseudospectrum.exact_bartlett,
                                   signal_func=signals.sinus)
    
    
    assert np.abs(experement.single_error(averge, cfg.target_phi)) <= np.abs(experement.single_error(single, cfg.target_phi))
