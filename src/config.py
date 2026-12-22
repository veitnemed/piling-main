import numpy as np
from types import SimpleNamespace

def comon_consts():

    return SimpleNamespace(
            
            fs = 8800,                          # ЧАСТОТА ДИСКРЕТИЗАЦИИ,
            N = 10000,                          # КОЛИЧЕСТВО ОТСЧЁТОВ,
            dphi = 0.001,                       # Шаг поиска угла 0.0003, 
            main_seed = 1,                      # НАЧАЛЬНОЕ СОСТОЯНИЕ ГЕНЕРАТОРА СЛУЧАЙНЫХ ЧИСЕЛ
            snr = 2,                            # ОТНОШЕНИЕ СИГНАЛ/ШУМ,
            signal_snr = 2,                     # ОТНОШЕНИЕ ДЕТЕРМИНОВАННОГО СИГНАЛА К СВОИМ ВОЗМУЩЕНИЯМ
            snr_pressure = 2,                   # ОТНОШЕНИЕ ДЕТЕРМИНОВАННОГО СИГНАЛА В КАНАЛЕ ДАВЛЕНИЯ
            snr_speed = 2,                      # ОТНОШЕНИЕ ДЕТЕРМИНОВАННОГО СИГНАЛА В КАНАЛЕ СКОРОСТИ
            M = 5,                              # КОЛИЧЕСТВО ДАТЧИКОВ
            R = 0.4,                            # РАДИУС РЕШЁТКИ АВП
            f0 = 40,                            # ЦЕНТРАЛЬНАЯ ЧАСТОТА ГАРМОНИЧЕСКОГО СИГНАЛА,
            A = 0.1,                            # АМПЛИТУДА СИГНАЛА,
            p_max = 0.1,                        # параметр импульса,
            c = 343.26,                         # СКОРОСТЬ ЗВУКА,
            duration_pulse = 0.05,              # ДЛИТЕЛЬНОСТЬ ИМПУЛЬСНОГО СИГНАЛА,
            realisation_count = 10,             # КОЛИЧЕСТВО РЕАЛИЗАЦИЙ ШУМА, ЕСЛИ УСТАНОВЛЕНО 10 ЭТО ДЛЯ ОТЛАДКИ
            target_phi = np.pi / 3,             # АЗИМУТ ПОД КОТОРЫМ ПРИХОДИТ ИСГНАЛ (ТО ЧТО ОЦЕНИВАЕМ)
            const_radian = (np.pi / 180) ** 2,
            k = 0.5,                            # коэффицент для полосы решетки
            fig_size = (14, 6),
            single_sensor_count = 1            # КОЛИЧЕСТВО ОДИНОЧНЫХ АВП (МЕТОД УСРЕДНЕНИЯ НЕЗАВИСИМЫХ РЕАЛИЗАЦИЙ)
    )
# ALPHA = 10
# RMS_ALPHA = 10

def deriveds_consts(comons: SimpleNamespace):

    return SimpleNamespace(
        dt = 1 / comons.fs,
        duration_all = (comons.N - 1) * (1 / comons.fs),
        center_pulse = (comons.N - 1) * (1 / comons.fs) / 2,
        amount_phi = int(2 * np.pi / comons.dphi)
    )

def derived_vectors(comons: SimpleNamespace):
    SNR_VALUES = np.arange(0.1, 5.1,0.25)
    
    return SimpleNamespace(
            time_vector = np.arange(comons.N) * (1 / comons.fs),
            freq_vector = np.fft.fftshift(np.fft.fftfreq(comons.N, d = 1 / comons.fs)),
            source_vector = np.linspace(0, 2 * np.pi, int(2 * np.pi / comons.dphi), endpoint=False),
        # ДИАПАЗОНЫ

            dphi_values = np.linspace(0.0001, 0.001, 20),  
            sensor_values = [1, 5, 7, 10, 12, 15, 17, 20],
            snr_values = SNR_VALUES,

            n_values = np.linspace(500,20000,40,dtype="int64"),
            noise_level_values = comons.A / np.sqrt(SNR_VALUES),
            radius_values = np.linspace(0.1, 1, 10),
            sdn_values = comons.A / np.sqrt(np.array(SNR_VALUES)),
            athimuths_values = np.linspace(0, 2 * np.pi, 9, endpoint=True),
            freq_values = np.linspace(1, 100, 25),
            duration_values = list(np.linspace(0.0001, 0.001, 40))[::-1],
            main_rng=np.random.default_rng(comons.main_seed))


def create_parameters_config() -> SimpleNamespace:
    """Создание конфигурации"""

    comons = comon_consts()
    derived = deriveds_consts(comons)
    vectors = derived_vectors(comons)

    return SimpleNamespace(
        **vars(comons),
        **vars(derived),        
        **vars(vectors)
    )

def update_sns(full_config: SimpleNamespace):


    comons = comon_consts()
    # Выделяем из общего конфига конфигурацию независмых паарметров 
    for key in vars(comons).keys():
        setattr(comons, key, getattr(full_config, key))

    # Затем собираем новый полный конфиг 
    derived = deriveds_consts(comons)
    vectors = derived_vectors(comons)

    result = SimpleNamespace(
        **vars(comons),
        **vars(derived),        
        **vars(vectors)
    )

    # Восстанввливаем сосстояние генератора 
    result.main_rng = full_config.main_rng
    
    return result
    


# ========== ИНИЦИАЛИЗАЦИЯ =======
# ========================


def init_rng(main_seed: int = comon_consts().main_seed):
    """Инциализация стартового конфига"""

    parametrs = create_parameters_config()
    parametrs.main_rng = np.random.default_rng(main_seed)
    parametrs.main_seed = main_seed
    return parametrs


def restart_rng(configs: SimpleNamespace) -> SimpleNamespace:
    """Сброс генератора"""
    import copy

    new_config = copy.deepcopy(configs)
    new_config.main_rng = np.random.default_rng(new_config.main_seed)
    return new_config


def shake_rng(configs: SimpleNamespace) -> SimpleNamespace:
    """Случайное значение генератора"""
    import copy

    new_config = copy.deepcopy(configs)
    new_config.main_seed = np.random.randint(1,1e6)
    new_config.main_rng = np.random.default_rng(new_config.main_seed)
    return new_config
