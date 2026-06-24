"""
Mini sistema de produccion rural
Semana 8 - Ejercicios practicos de logica y resolucion de problemas

Este programa permite registrar la produccion de leche, maiz y yuca durante varios dias.
Luego calcula totales, promedios, maximos y minimos, y guarda un reporte en un archivo de texto.

El codigo esta escrito de manera sencilla para que los estudiantes puedan leerlo,
ejecutarlo, comprenderlo y mejorarlo.
"""


def pedir_numero_positivo(mensaje):
    """
    Pide un numero al usuario y valida que no sea negativo.

    Parametro:
        mensaje: texto que se muestra al usuario.

    Retorna:
        Un numero decimal mayor o igual a cero.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un numero valido. Intente de nuevo.")


def mostrar_instrucciones():
    """Muestra instrucciones claras para el usuario."""
    print("\nINSTRUCCIONES DEL SISTEMA")
    print("1. Elija 'Registrar produccion' para ingresar datos diarios.")
    print("2. Ingrese solo numeros cuando se le pida cantidad de litros o kilos.")
    print("3. Se registran leche, maiz y yuca por dia.")
    print("4. Al finalizar, se muestra el reporte y se guarda un archivo 'reporte_produccion.txt'.")


def obtener_dia_mayor_menor(producciones):
    """Retorna el dia con mayor y menor valor de una lista de producciones."""
    dia_mayor = max(range(1, len(producciones) + 1), key=lambda i: producciones[i - 1])
    dia_menor = min(range(1, len(producciones) + 1), key=lambda i: producciones[i - 1])
    return dia_mayor, producciones[dia_mayor - 1], dia_menor, producciones[dia_menor - 1]


def calcular_total_y_promedio(producciones, dias):
    """Calcula la suma y el promedio de una lista de producciones."""
    total = sum(producciones)
    promedio = total / dias if dias > 0 else 0
    return total, promedio


def registrar_produccion(dias):
    """Registra la produccion diaria de leche, maiz y yuca."""
    leche_diaria = []
    maiz_diario = []
    yuca_diaria = []

    for dia in range(1, dias + 1):
        print(f"\nDia {dia}")
        leche = pedir_numero_positivo("Escriba cuantos litros de leche se produjeron hoy. Use solo numeros: ")
        maiz = pedir_numero_positivo("Escriba cuantos kilos de maiz se cosecharon hoy. Use solo numeros: ")
        yuca = pedir_numero_positivo("Escriba cuantos kilos de yuca se cosecharon hoy. Use solo numeros: ")

        leche_diaria.append(leche)
        maiz_diario.append(maiz)
        yuca_diaria.append(yuca)

    return leche_diaria, maiz_diario, yuca_diaria


def crear_reporte(dias, leche_diaria, maiz_diario, yuca_diaria, min_leche, min_maiz):
    """Genera los datos del reporte y retorna las lineas que se van a mostrar y guardar."""
    total_leche, promedio_leche = calcular_total_y_promedio(leche_diaria, dias)
    total_maiz, promedio_maiz = calcular_total_y_promedio(maiz_diario, dias)
    total_yuca, promedio_yuca = calcular_total_y_promedio(yuca_diaria, dias)

    leche_mayor_dia, leche_mayor, leche_menor_dia, leche_menor = obtener_dia_mayor_menor(leche_diaria)
    maiz_mayor_dia, maiz_mayor, maiz_menor_dia, maiz_menor = obtener_dia_mayor_menor(maiz_diario)
    yuca_mayor_dia, yuca_mayor, yuca_menor_dia, yuca_menor = obtener_dia_mayor_menor(yuca_diaria)

    lineas = [
        "==============================",
        "REPORTE FINAL DE PRODUCCION",
        "==============================",
        f"Dias registrados: {dias}",
        f"Total de leche: {total_leche:.2f} litros",
        f"Promedio diario de leche: {promedio_leche:.2f} litros",
        f"Total de maiz: {total_maiz:.2f} kilos",
        f"Promedio diario de maiz: {promedio_maiz:.2f} kilos",
        f"Total de yuca: {total_yuca:.2f} kilos",
        f"Promedio diario de yuca: {promedio_yuca:.2f} kilos",
        "",
        "Alertas:",
    ]

    if promedio_leche < min_leche:
        lineas.append("- Alerta: la produccion promedio de leche es baja.")
    else:
        lineas.append("- La produccion promedio de leche es adecuada.")

    if promedio_maiz < min_maiz:
        lineas.append("- Alerta: la produccion promedio de maiz es baja.")
    else:
        lineas.append("- La produccion promedio de maiz es adecuada.")

    lineas.extend([
        "",
        "Resumen de dias:",
        f"- Dia con mayor produccion de leche: Dia {leche_mayor_dia} ({leche_mayor:.2f} litros)",
        f"- Dia con menor produccion de leche: Dia {leche_menor_dia} ({leche_menor:.2f} litros)",
        f"- Dia con mayor produccion de maiz: Dia {maiz_mayor_dia} ({maiz_mayor:.2f} kilos)",
        f"- Dia con menor produccion de maiz: Dia {maiz_menor_dia} ({maiz_menor:.2f} kilos)",
        f"- Dia con mayor produccion de yuca: Dia {yuca_mayor_dia} ({yuca_mayor:.2f} kilos)",
        f"- Dia con menor produccion de yuca: Dia {yuca_menor_dia} ({yuca_menor:.2f} kilos)",
    ])

    return lineas


def mostrar_lineas(lineas):
    """Imprime una lista de lineas por pantalla."""
    for linea in lineas:
        print(linea)


def guardar_reporte_archivo(lineas, nombre_archivo="reporte_produccion.txt"):
    """Guarda las lineas del reporte en un archivo de texto."""
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")

    print(f"\nEl reporte se ha guardado en el archivo '{nombre_archivo}'.")


def pedir_minimos():
    """Pide al usuario los valores minimos esperados para las alertas."""
    print("\nDefina los valores minimos esperados para generar alertas:")
    min_leche = pedir_numero_positivo("Ingrese el minimo esperado de leche por dia (litros): ")
    min_maiz = pedir_numero_positivo("Ingrese el minimo esperado de maiz por dia (kilos): ")
    return min_leche, min_maiz


def mostrar_menu():
    """Muestra el menu principal del programa."""
    print("\nMENU PRINCIPAL")
    print("1. Registrar produccion")
    print("2. Ver instrucciones")
    print("3. Salir")


def main():
    """Funcion principal del programa."""
    print("MINI SISTEMA DE PRODUCCION RURAL")
    print("Este programa registra leche, maiz y yuca durante varios dias.")

    while True:
        mostrar_menu()
        opcion = input("Escriba el numero de la opcion deseada: ")

        if opcion == "1":
            dias = int(pedir_numero_positivo("\nIngrese la cantidad de dias a registrar: "))
            if dias == 0:
                print("No se puede calcular produccion con cero dias. Elija otra opcion.")
                continue

            min_leche, min_maiz = pedir_minimos()
            leche_diaria, maiz_diario, yuca_diaria = registrar_produccion(dias)
            lineas_reporte = crear_reporte(dias, leche_diaria, maiz_diario, yuca_diaria, min_leche, min_maiz)
            mostrar_lineas(lineas_reporte)
            guardar_reporte_archivo(lineas_reporte)
        elif opcion == "2":
            mostrar_instrucciones()
        elif opcion == "3":
            print("Gracias por usar el sistema. Hasta luego.")
            break
        else:
            print("Opcion no valida. Escriba 1, 2 o 3.")


if __name__ == "__main__":
    main()
