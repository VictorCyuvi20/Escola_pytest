import pytest
from escola.aluno import calcular_media

def test_com_lista_vazia_xd():
    # DEFININDO ENTRADA
    entrada = []

    # EXECUTANDO  A FUNÇÃO E ESPERANDO O ERRO
    with pytest.raises(ValueError, match="não é permitido uma lista vazia"):
        calcular_media(entrada)


def test_consultaString_media():
    entrada = ["ola", 3.0]

    with pytest.raises(TypeError, match="nota invalida"):
        calcular_media(entrada)

def test_verifica_valor_negativo():

    entrada = [-10.0, 8.0, 9.0]

    with pytest.raises(ValueError, match="Limite da nota \[0, 10\]"):
        calcular_media(entrada)

def test_verifica_valor_maior_que_dez():

    entrada = [10.0, 80.0, 9.0]

    with pytest.raises(ValueError, match="Limite da nota \[0, 10\]"):
        calcular_media(entrada)
