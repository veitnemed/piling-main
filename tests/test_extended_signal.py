import numpy as np
import src.config as config
import src.signals as signals
from copy import deepcopy

def test_conunt_extended_samples():

    cfg_default = config.init_rng()
    cfg = deepcopy(cfg_default)
    max_tau = cfg.R / cfg.c
    extra_samples = int(max_tau // cfg.dt)
    cfg.N = cfg.N + 2 * extra_samples
    extended_signal = signals.extended_signal(cfg_default, signals.lorenth)

    assert len(extended_signal) == cfg.N
