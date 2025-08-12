def calcular_media(notas: list[float]) -> float:
    """
    Calcula a média de uma lista de notas.

    Parâmetros:
    notas (list[float]): Lista de notas a serem calculadas
    
    Retorna:
    float: A média das notas, arredondada para uma casa decimal 
    """
    # Verificando se 'notas' é uma lista
    if not isinstance(notas, list):
        raise TypeError("nota invalida")
    
    # Verificando se a lista está vazia
    if len(notas) == 0:
        raise ValueError("não é permitido uma lista vazia")

    # Verificando se todos os elementos são números (float ou int)
    for nota in notas:
        if not isinstance(nota, (int, float)):

            raise TypeError("nota invalida")
               
        if nota < 0 or nota > 10:
            
            raise ValueError("Limite da nota [0, 10]")

    
    # Calculando a média
    media = sum(notas) / len(notas)
    
    # Retornando a média arredondada para 1 casa decimal
    return round(media, 1)
