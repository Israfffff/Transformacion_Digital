def calcular_promedio(numeros: list[float]) -> float:
    """Calcula el promedio aritmético de una lista de valores numéricos.

    Args:
        numeros (list[float]): Lista de números enteros o decimales a promediar.

    Returns:
        float: Resultado de dividir la suma total entre la cantidad de elementos.

    Raises:
        ValueError: Si la lista proporcionada se encuentra vacía.
        TypeError: Si alguno de los elementos de la lista no es de tipo numérico.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía para calcular el promedio.")

    if not all(isinstance(valor, (int, float)) for valor in numeros):
        raise TypeError("Todos los elementos de la lista deben ser numéricos.")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas_parcial = [8.5, 9.0, 10.0, 7.5]
    promedio_final = calcular_promedio(notas_parcial)
    print(f"El promedio calculado es: {promedio_final:.2f}")
