import math

def calculate_pelmeni_line(
    Qsut,   # суточная выработка, т
    t,      # продолжительность смены, ч
    a_t,    # массовая доля теста, %
    r_pa,   # производительность пельменного автомата, т/ч
    r_tm,   # производительность тестомесильной машины, т/ч
    r_k,    # производительность куттера, т/ч
    a_f=None, a_m=None, a_y=None, a_s=None, a_sp=None  # если нужно компонентно
):
    """
    Возвращает:
    n_pa — количество пельменных автоматов
    n_tm — количество тестомесильных машин
    n_k  — количество куттеров
    """

    # --- I. Производство пельменей ---
    P_tl_pelmeni = Qsut / (2 * t)

    n_pa = math.ceil(P_tl_pelmeni / r_pa)

    # --- II. Подготовка теста ---
    a_t_frac = a_t / 100
    P_tl_dough = P_tl_pelmeni * a_t_frac

    n_tm = math.ceil(P_tl_dough / r_tm)

