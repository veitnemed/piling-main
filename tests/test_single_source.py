import src.config as config
import src.plotting as ploting
import src.experement as experement
import src.pseudospectrum as pseudospectrum
import src.signals as signals
import src.steerings as steerings
import numpy as np

def test_average_est():
    cfg = config.init_rng()
    cfg.M = 1
    cfg.target_phi = np.pi / 4
    single = experement.single_est(configuration=cfg,
                                   steering_matrix=steerings.complex_steering_matrix,
                                   pseudospectrum_func=pseudospectrum.exact_bartlett,
                                   signal_func=signals.sinus)
    
    averge = experement.averge_est(configuration=cfg,
                                   steering_matrix=steerings.complex_steering_matrix,
                                   pseudospectrum_func=pseudospectrum.exact_bartlett,
                                   signal_func=signals.sinus)
    
    
    assert experement.single_error(averge, cfg.target_phi) <= experement.single_error(single, cfg.target_phi)
