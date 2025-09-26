def ventas_semana():
    # Entradas
    ventas = []
    dias_semana = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
    
    # Proceso: Lectura de datos
    print("Ingrese las ventas de la semana:")
    for i in range(7):
        venta = float(input(f"{dias_semana[i]}: $"))
        ventas.append(venta)
    
    # Proceso: Calculos
    total_semana = sum(ventas)
    promedio_diario = total_semana / 7
    venta_maxima = max(ventas)
    dia_maximo = dias_semana[ventas.index(venta_maxima)]
    
    # Salidas
    print(f"\n--- RESULTADOS ---")
    print(f"Total vendido en la semana: ${total_semana:.2f}")
    print(f"Promedio diario: ${promedio_diario:.2f}")
    print(f"Dia con venta maxima: {dia_maximo} (${venta_maxima:.2f})")
    
    return ventas, total_semana, promedio_diario, dia_maximo, venta_maxima

# Ejecutar funcion
ventas_semana()