def clean_cpf(cpf: str) -> str:
    return ''.join(filter(str.isdigit, cpf or ''))

def valid_cpf(cpf: str) -> bool:
    cpf = clean_cpf(cpf)
    if len(cpf) != 11:
        return False
    if cpf == cpf[0] * 11:
        return False
    def calc_digit(cpf_partial: str) -> int:
        s = 0
        for i, v in enumerate(cpf_partial, start=1):
            s += int(v) * (len(cpf_partial) + 1 - i)
        r = (s * 10) % 11
        return 0 if r == 10 else r
    d1 = calc_digit(cpf[:9])
    d2 = calc_digit(cpf[:9] + str(d1))
    return cpf[-2:] == f"{d1}{d2}"
