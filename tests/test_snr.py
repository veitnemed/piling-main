import src.config as config
import src.signals as signals
import numpy as np


def test_inf_snr():
    """Тест проверяет кооректность обработки случая snr = inf
    В данном случае шум должен быть нулевой"""

    cfg = config.init_rng()
    energy_signal = 1

    child_seeds = cfg.rng.bit_generator.seed_seq.spawn(1)
    rng = np.random.default_rng(child_seeds[0])

    noise = signals.noise(cfg = cfg,
                                rng = rng,
                                signal_energy = energy_signal,
                                snr = np.inf)                                
  
    assert all([n == 0 for n in noise])
                               
    
