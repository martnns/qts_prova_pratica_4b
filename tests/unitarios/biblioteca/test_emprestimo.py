# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_sem_atraso():
    assert calcular_multa_atraso(0) == 0.0

def test_negativo():
    assert calcular_multa_atraso(-1) == 0.0

def test_um_dia_atraso():
    assert calcular_multa_atraso(1) == 1.5

def test_dois_dias_de_atraso():
    assert calcular_multa_atraso(2) == 3.00

def test_tres_dias_de_atraso():
    assert calcular_multa_atraso(3) == 4.50

def test_quatro_dias_de_atraso():
    assert calcular_multa_atraso(4) == 6.00

def test_cinco_dias_de_atraso():
    assert calcular_multa_atraso(5) == 7.50

def test_seis_dias_de_atraso():
    assert calcular_multa_atraso(6) == 9.00

def test_sete_dias_de_atraso():
    assert calcular_multa_atraso(7) == 10.50

def test_oito_dias_de_atraso():
    assert calcular_multa_atraso(8) == 29.00

def test_nove_dias_de_atraso():
    assert calcular_multa_atraso(9) == 32.00

def test_dez_dias_de_atraso():
    assert calcular_multa_atraso(10) == 35.00



def test_desconto_professor():
    assert calcular_multa_atraso(4, "professor") == 3.0


def test_professor_com_atraso_de_dez_dias():
    assert calcular_multa_atraso(10, "professor") == 17.5


def test_professor_com_espacos_no_nome():
    assert calcular_multa_atraso(4, " Professor ") == 3.0


def test_professor_com_letras_maiusculas():
    assert calcular_multa_atraso(4, "PROFESSOR") == 3.0


def test_desconto_funcionario():
    assert calcular_multa_atraso(10, "funcionario") == 28.0


def test_limite_maximo_da_multa():
    assert calcular_multa_atraso(25, "aluno") == 60.0

