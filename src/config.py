import numpy as np
from types import SimpleNamespace

def comon_values():

    # ====== ПАРАМЕТРЫ МОДЕЛИ ======
    # =====================================

    N = 10000 # КОЛИЧЕСТВО ОТСЧЁТОВ
    FS = 8800  # ЧАСТОТА ДИСКРЕТИЗАЦИИ
    DPHI = 0.001  # Шаг поиска угла 0.0003

    DT = 1 / FS  # ШАГ ДИСКРЕТИЗАЦИИ
    DF = FS / N  # ШАГ ПО ЧАСТОНОЙ ОСИ

    GLOBAL_SEED = 1  # НАЧАЛЬНОЕ СОСТОЯНИЕ ГЕНЕРАТОРА СЛУЧАЙНЫХ ЧИСЕЛ

    DURATION_ALL = (N - 1) * DT  # ДЛИТЕЛЬНОСТЬ НА ВСЕЙ ОСИ ВРЕМЕНИ
    SPEED_ON_SOUND = 343.26  # СКОРОСТЬ ЗВУКА


    # ====== ПАРАМЕТРЫ КОНФИГУРАЦИИ ======
    # =====================================

    REALISATION_COUNT =  10 # КОЛИЧЕСТВО РЕАЛИЗАЦИЙ ШУМА
    M = 5  # КОЛИЧЕСТВО ДАТЧИКОВ
    SNR = 2  # ОТНОШЕНИЕ СИГНАЛ/ШУМ
    BETTA_PULSE = 0.05 # ДЛИТЕЛЬНОСТЬ ИМПУЛЬСНОГО СИГНАЛА
    F_GARMONIC =40 # ЦЕНТРАЛЬНАЯ ЧАСТОТА ГАРМОНИЧЕСКОГО СИГНАЛА
    CENTER_PULSE = DURATION_ALL / 2  # ЦЕНТР ИМПУЛЬСНОГО СИГНАЛА

    A = 0.1  # АМПЛИТУДА СИГНАЛА
    LORENTZ_P_MAX = 0.1 # параметр импульса
    K = 0.5  # коэффицент для полосы решетки

    RADIUS = 0.4  # РАДИУС РЕШЁТКИ АВП

    TARGET_PHI = np.pi / 3  # АЗИМУТ ПОД КОТОРЫМ ПРИХОДИТ ИСГНАЛ (ТО ЧТО ОЦЕНИВАЕМ)
    AMOUNT_PHI = int(2 * np.pi / DPHI)  # Количество значений угла
    CONST_RADIAN = (np.pi / 180) ** 2

    return {
            "dt": DT,
            "df": DF,
            "dphi": DPHI, 
            "snr": SNR,
            "M": M,
            "duration_all": DURATION_ALL,
            "N": N,
            "fs": FS,
            "R": RADIUS,
            "f0": F_GARMONIC,
            "A": A,
            "p_max": LORENTZ_P_MAX,
            "c": SPEED_ON_SOUND,
            "duration_pulse": BETTA_PULSE,
            "realisation_count": REALISATION_COUNT,
            "target_phi": TARGET_PHI,
            "main_seed": GLOBAL_SEED,
            "center_pulse": CENTER_PULSE,
            "amount_phi": AMOUNT_PHI,
            "const_radian": CONST_RADIAN,
            "k": K,
            "fig_size": (14, 6),
        }

def comon_values():

    # ====== ПАРАМЕТРЫ МОДЕЛИ ======
    # =====================================



    
    DT = 1 / FS  # ШАГ ДИСКРЕТИЗАЦИИ
    DF = FS / N  # ШАГ ПО ЧАСТОНОЙ ОСИ



    DURATION_ALL = (N - 1) * DT  # ДЛИТЕЛЬНОСТЬ НА ВСЕЙ ОСИ ВРЕМЕНИ
   


    # ====== ПАРАМЕТРЫ КОНФИГУРАЦИИ ======
    # =====================================




    BETTA_PULSE = 0.05 # ДЛИТЕЛЬНОСТЬ ИМПУЛЬСНОГО СИГНАЛА
    F_GARMONIC =40 # ЦЕНТРАЛЬНАЯ ЧАСТОТА ГАРМОНИЧЕСКОГО СИГНАЛА
    CENTER_PULSE = DURATION_ALL / 2  # ЦЕНТР ИМПУЛЬСНОГО СИГНАЛА

  

 

    TARGET_PHI = np.pi / 3  # АЗИМУТ ПОД КОТОРЫМ ПРИХОДИТ ИСГНАЛ (ТО ЧТО ОЦЕНИВАЕМ)
    AMOUNT_PHI = int(2 * np.pi / DPHI)  # Количество значений угла
    CONST_RADIAN = (np.pi / 180) ** 2

    return SimpleNamespace(
            
            dt = 10000,

            df = ,
            dphi = 0.001  # Шаг поиска угла 0.0003, 
            snr = 2  # ОТНОШЕНИЕ СИГНАЛ/ШУМ,
            M = 5,  # КОЛИЧЕСТВО ДАТЧИКОВ
            duration_all = ,
            N = 10000, # КОЛИЧЕСТВО ОТСЧЁТОВ,
            fs = 8800 # ЧАСТОТА ДИСКРЕТИЗАЦИИ,
            R = 0.4,  # РАДИУС РЕШЁТКИ АВП
            f0 = 40, # ЦЕНТРАЛЬНАЯ ЧАСТОТА ГАРМОНИЧЕСКОГО СИГНАЛА,
            A = 0.1,  # АМПЛИТУДА СИГНАЛА,
            p_max = 0.1, # параметр импульса,
            c = 343.26,  # СКОРОСТЬ ЗВУКА,
            duration_pulse = 0.05 # ДЛИТЕЛЬНОСТЬ ИМПУЛЬСНОГО СИГНАЛА,
            realisation_count = 10, # КОЛИЧЕСТВО РЕАЛИЗАЦИЙ ШУМА,
            target_phi = np.pi / 3,  # АЗИМУТ ПОД КОТОРЫМ ПРИХОДИТ ИСГНАЛ (ТО ЧТО ОЦЕНИВАЕМ)
            main_seed = 1,  # НАЧАЛЬНОЕ СОСТОЯНИЕ ГЕНЕРАТОРА СЛУЧАЙНЫХ ЧИСЕЛ
            center_pulse =,
            amount_phi =,
            const_radian = (np.pi / 180) ** 2,
            k = 0.5,  # коэффицент для полосы решетки
            fig_size = (14, 6)
    
    )
# ALPHA = 10
# RMS_ALPHA = 10


# ========== КОНФИГУРАЦИЯ =======
# ================================

def dirived_values(comons: dict):
    SNR_VALUES = np.linspace(0.5, 10, 10)

    return dict(
            time_vector = np.arange(comons["N"]) * comons["dt"],
            freq_vector = np.fft.fftshift(np.fft.fftfreq(comons["N"], d=1 / comons["fs"])),
            source_vector = np.linspace(0, 2 * np.pi, comons["amount_phi"], endpoint=False),
        # ДИАПАЗОНЫ

            source_matrix = [np.linspace(0, 2 * np.pi,amount_phi , endpoint=False) 
                             for amount_phi in 
                             (list(np.arange(10, 100, 20, dtype="int64")))],    
            sensor_values = [1, 5, 7, 10, 12, 15, 17, 20],
            # resolution_values = list(np.arange(10, 100, 20, dtype="int64")),
            snr_values = SNR_VALUES,
            noise_level_values = comons["A"] / np.sqrt(SNR_VALUES),
            radius_values = np.linspace(0.1, 1, 10),
            sdn_values = comons["A"] / np.sqrt(np.array(SNR_VALUES)),
            athimuths_values = np.linspace(0, 2 * np.pi, 9, endpoint=True),
            freq_values = np.linspace(1, 100, 25),
            duration_values = list(np.linspace(0.0001, 0.001, 40))[::-1],
            main_rng=np.random.default_rng(comons["main_seed"]))

def create_parameters_config() -> SimpleNamespace:
    """Создание конфигурации"""
    comons = comon_values()

    div_values = dirived_values(comons)

    return SimpleNamespace(
        **div_values,        
        **comons
    )


# ========== ИНИЦИАЛИЗАЦИЯ =======
# ========================


def init_rng(main_seed: int = comon_values()["main_seed"]):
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
