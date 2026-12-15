def pwr(base, exp):
    if exp == 0:
        return 1
    return base * pwr(base, exp - 1)