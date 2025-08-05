def calcular_media(notas:list[float]) -> float:

    if not isinstance(notas,list[float]):
        raise ValueError("as notas não estão em uma lista")
    


    # É UMA LISTA VAZIA?
    if len(notas) == 0:

        raise ValueError("não é permitido uma lista vazia")
    
    media = sum(notas) / len(notas)

    return float(f"{media:.1f}")