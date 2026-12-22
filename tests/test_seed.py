import src.config as config
import src.pseudospectrum as pseudospectrum
import numpy as np
import src.experement as experement
import src.signals as signals
import src.model as model
import src.steerings as steerings


def test_some_avp_signals():
    configs = config.init_rng(42)
    configs1 = config.init_rng(42)
    p_t = signals.sinus(configs)
    e_t = signals.calculate_energy(p_t, configs.time_vector)

    signals1 = model.avp_signals(p_t, configs, e_t)
    signals2 = model.avp_signals(p_t, configs1, e_t)
    assert all(np.array_equal(signals1[key], signals2[key]) for key in signals1)


def test_different_avp_signals():
    configs = config.init_rng(1)
    p_t = signals.sinus(configs)
    e_t = signals.calculate_energy(p_t, configs.time_vector)
    signals1 = model.avp_signals(p_t, configs, e_t)

    configs1 = config.init_rng(2)
    signals2 = model.avp_signals(p_t, configs1, e_t)
    assert any(not np.array_equal(signals1[key], signals2[key]) for key in signals1)



def test_full_experiment():
    configs1 = config.init_rng()
    configs2 = config.init_rng()
    configs1.realisation_count = 2
    configs2.realisation_count = 2
    var_bartlett_vs_snr1 = experement.stat_vs_params(
        configuration=configs1,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=configs1.snr_values,
    )

    var_bartlett_vs_snr2 = experement.stat_vs_params(
        configuration=configs2,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=configs2.snr_values,
    )
    assert np.array_equal(var_bartlett_vs_snr1, var_bartlett_vs_snr2) is True



def test_is_random_start_true():
    """Тест проверяет что система может получить две независимых результата"""
    result = []

    for _ in range(5):
        
        cfg1 = config.init_rng()
        cfg2 = config.init_rng()

        cfg1.realisation_count = 3
        cfg2.realisation_count = 3

        var_bartlett_vs_snr1 = experement.stat_vs_params(
        configuration=cfg1,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=cfg1.snr_values,
        is_random_start = True 
    )

    var_bartlett_vs_snr2 = experement.stat_vs_params(
        configuration=cfg2,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=cfg2.snr_values,
        is_random_start = True
    )
    result.append(np.array_equal(var_bartlett_vs_snr1, var_bartlett_vs_snr2) is False)
    assert any(result)



def test_is_crn_false():
    """Тест проверяет что система может получить две независимых результата при CRN = False"""


 
    cfg = config.init_rng(main_seed=42)
    snr_values_test = [0.001]*10
    cfg.realisation_count = 3
    
    
    result = experement.stat_vs_params(
        configuration=cfg,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=snr_values_test,
        is_random_start = False,
        is_CRN = False
    )


    

    assert any([result[0] != result[idx] for idx in range(1,10)])


def test_is_crn_true():
    """Тест проверяет что система может получить два одинаковых результата при CRN = False"""


 
    cfg = config.init_rng(main_seed=42)
    snr_values_test = [0.001]*10
    cfg.realisation_count = 3
    
    
    result = experement.stat_vs_params(
        configuration=cfg,
        pseudospectrum_func=pseudospectrum.approx_bartlett,
        signal_func=signals.sinus,
        parametr_name="snr",
        steering_func=steerings.approx_steering_matrix,
        parametr_values=snr_values_test,
        is_random_start = False,
        is_CRN = True
    )


    

    assert all([result[0] == result[idx] for idx in range(1,10)])


def test_equality_rng():
    general_seed = 42
    original = config.init_rng(general_seed)

    config1 = config.restart_rng(original)
    config2 = config.restart_rng(original)

    p_t1 = signals.sinus(config1)
    e_t1 = signals.calculate_energy(p_t1, config1.time_vector)
    noise1 = signals.noise(config1, config1.main_rng, e_t1, config1.snr)

    p_t2 = signals.sinus(config2)
    e_t2 = signals.calculate_energy(p_t2, config2.time_vector)
    noise2 = signals.noise(config2, config2.main_rng, e_t2, config2.snr)

    assert np.array_equal(noise1, noise2)



def test_shake_rng():
    
    configs = config.init_rng()
    

    shake_configs1 = config.shake_rng(configs)
    shake_configs2 = config.shake_rng(configs)

    assert shake_configs1.main_seed != shake_configs2.main_seed


        
    


    
 

