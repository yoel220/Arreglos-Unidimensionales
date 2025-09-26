def invertir_arreglo():
    # Entradas
    numeros = []
    
    # Proceso: Lectura de datos
    print("Ingrese 6 numeros:")
    for i in range(6):
        num = float(input(f"Numero {i+1}: "))
        numeros.append(num)
    
    # Proceso: Inversion
    numeros_invertidos = numeros[::-1]  # Slice para invertir
    
    # Salidas
    print(f"\n--- ARREGLO INVERTIDO ---")
    print(f"Original: {numeros}")
    print(f"Invertido: {numeros_invertidos}")
    
    # Alternativa manual (para mostrar el proceso)
    print(f"\n--- INVERSION MANUAL ---")
    invertido_manual = []
    for i in range(len(numeros)-1, -1, -1):
        invertido_manual.append(numeros[i])
    print(f"Invertido (manual): {invertido_manual}")
    
    return numeros, numeros_invertidos

# Ejecutar funcion
invertir_arreglo()