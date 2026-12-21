import src.config as config
import src.plotting as ploting
from unittest.mock import patch

def test_arg_range_config_table():
    configs = config.init_rng()
    
    with patch("matplotlib.pyplot.show"):
        ploting.config_table(configs, (1,2))
        ploting.config_table(configs)