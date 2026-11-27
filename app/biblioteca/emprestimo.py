
def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:

    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= 7:
        multa = dias_atraso * 1.50
    else:
        multa = (dias_atraso * 3.00) + 5.00

    return multa
