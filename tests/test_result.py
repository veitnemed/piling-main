import numpy as np
import src.config as config
import src.signals as signals
import src.steerings as steerings
import src.model as model
import src.experement as experiment
import src.pseudospectrum as pseudospectrum


def test_result_approx_bartlet():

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