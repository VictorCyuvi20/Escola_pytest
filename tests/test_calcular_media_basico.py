from escola.aluno import calcular_media
import pytest

# TESTE BÁSICO COM ASSERT
# def test_Calcular_media_entrada_basica_sem_erro():

#     # DEFININDO AS ENTRADAS
#     entrada = [10.0, 5.0, 6.0,1.0]

#     # EXECUTANDO CÓDIGO
#     resultado = calcular_media(entrada)

#     # VERIFICO A SAÍDA
#     assert resultado == 5.5

# TESTE BÁSICO COM PARâMETROS
@pytest.mark.parametrize("entrada, situacao_esperada", 
                         [
                             ([0.0, 0.0, 0.0,0.0], 0),
                             ([10.0, 10.0, 10.0, 10.0], 10),
                             ([7.0], 7),
                             ([5.0, 8.8, 6.7,2.0, 5.3, 8.8, 9.9], 6.6),
                             ([5.8, 9.3], 7.6),
                             ([0.8, 0.0, 0.0], 0.3),
                             ([5, 6, 10], 7.0),
                         ])

def teste_calcular_media_com_parametro_sem_erro(entrada, situacao_esperada):
    resultado = calcular_media(entrada)

    assert resultado == situacao_esperada

