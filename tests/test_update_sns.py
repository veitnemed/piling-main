import src.config as config


def test_update():
    cfg = config.init_rng()
    # amount_phi_default = cfg.amount_phi 
    
    setattr(cfg,"dphi",0.1)

    new_cfg = config.update_sns(cfg)


    assert new_cfg.amount_phi != cfg.amount_phi

