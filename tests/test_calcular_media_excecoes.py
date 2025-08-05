import pytest
from escola.aluno import calcular_media

def test_com_lista_vazia_xd():
    # DEFININDO ENTRADA
    entrada = []

    # EXECUTANDO  A FUNÇÃO E ESPERANDO O ERRO
    with pytest.raises(ValueError, match="não é permitido uma lista vazia"):
        calcular_media(entrada)