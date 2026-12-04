"""Данный модулт предназначен для проверки точности методов
Предполагается, что при snr = 100 максимум псевдоспектра соответвствует истинному значению азимута в пределах шага поиска по углу"""

import numpy as np
import src.config as config
import src.signals as signals
import src.steerings as steerings
import src.model as model
import src.experement as experiment
import src.pseudospectrum as pseudospectrum


def test_result_approx_bartlet():
    """Проверка алгоритма пеллинга для приближенного метода Барттлета"""

    configuration = config.init_rng()
    configuration.snr = 100
    phi = np.random.uniform(-np.pi, np.pi)
    configuration.target_phi = phi
    dphi = configuration.dphi

    tau_arrays = model.tau_array(configuration)
    W = model.covariation_matrix(model.channel_matrix(configuration, tau_arrays, signals.sinus), configuration.N)
    steering_value = steerings.approx_steering_matrix(configuration)
    single_est = experiment.single_est(configuration,
                                       steering_value, 
                                       pseudospectrum.approx_bartlett, 
                                       signals.sinus)
    
    assert abs(single_est - phi) <= dphi


def test_result_approx_capon():
    """Проверка алгоритма пеллинга для приближенного метода Кейпона"""

    configuration = config.init_rng()
    configuration.snr = 100
    phi = np.random.uniform(-np.pi, np.pi)
    configuration.target_phi = phi
    dphi = configuration.dphi

    tau_arrays = model.tau_array(configuration)
    W = model.covariation_matrix(model.channel_matrix(configuration, tau_arrays, signals.sinus), configuration.N)
    steering_value = steerings.approx_steering_matrix(configuration)
    single_est = experiment.single_est(configuration,
                                       steering_value, 
                                       pseudospectrum.approx_capon, 
                                       signals.sinus)
    
    assert abs(single_est - phi) <= dphi

def test_result_excact_barttlet():
    """Проверка алгоритма пеллинга для точного метода Барттлета"""

    configuration = config.init_rng()
    configuration.snr = 100
    phi = np.random.uniform(-np.pi, np.pi)
    configuration.target_phi = phi
    dphi = configuration.dphi

    tau_arrays = model.tau_array(configuration)
    W = model.covariation_matrix(model.channel_matrix(configuration, tau_arrays, signals.sinus), configuration.N)
    steering_value = steerings.complex_steering_matrix(configuration)
    single_est = experiment.single_est(configuration,
                                       steering_value, 
                                       pseudospectrum.exact_bartlett, 
                                       signals.sinus)
    
    assert abs(single_est - phi) <= dphi


def test_result_excact_capon():
    """Проверка алгоритма пеллинга для точного метода Кейпона"""

    
    configuration = config.init_rng()
    configuration.snr = 100
    phi = np.random.uniform(-np.pi, np.pi)
    configuration.target_phi = phi
    dphi = configuration.dphi

    tau_arrays = model.tau_array(configuration)
    W = model.covariation_matrix(model.channel_matrix(configuration, tau_arrays, signals.sinus), configuration.N)
    steering_value = steerings.complex_steering_matrix(configuration)
    single_est = experiment.single_est(configuration,
                                       steering_value, 
                                       pseudospectrum.excact_capon, 
                                       signals.sinus)




    assert abs(single_est - phi) <= dphi