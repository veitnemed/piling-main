import src.config as config
import src.signals as signals
import numpy as np


def test_argument_snr_for_generate_noise():
    """Тест проверяет, что при генерации шума собственный snr из конфигурации не влияет на рассчет
    В стром дизайне моделирования рассчёт поймал бы ошибку деления на ноль"""

    cfg = config.init_rng()
    local_snr = 1
    global_snr = 0

    cfg.snr = global_snr
    energy_signal = 1

    child_seeds = cfg.main_rng.bit_generator.seed_seq.spawn(1)
    rng = np.random.default_rng(child_seeds[0])

    noise = signals.noise(configs = cfg,
                                rng = rng,
                                energy_signal = energy_signal,
                                snr = local_snr)                                

    assert np.var(noise, ddof = 1) > 0
                  