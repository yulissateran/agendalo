from agendalo.validaciones import validar_fecha


def texto_de_ocupacion(ocupacion):
    """Devuelve la ocupación con un decimal, o "Sin agenda" si no hay horas disponibles."""
    if ocupacion is None:
        return "Sin agenda"

    return f"{ocupacion:.1f} %"


def mostrar_reporte(clinica, fecha_inicio, fecha_fin):
    """Muestra la ocupación de cada médico y de toda la clínica en el periodo."""
    reporte = clinica.ocupacion_de_agenda(fecha_inicio, fecha_fin)

    print("\n===== CLINICA DIVINO NINO JESUS =====")
    print("       OCUPACION DE AGENDA POR MEDICO")
    print(f"Periodo: {fecha_inicio:%d/%m/%Y} al {fecha_fin:%d/%m/%Y}\n")
    print(f"{'Medico':<31}{'Disponibles':>13}{'Reservadas':>13}{'Ocupacion':>13}")
    print("-" * 70)

    for fila in reporte["filas"]:
        nombre = fila["medico"].nombre_completo()
        print(
            f"{nombre:<31}{fila['disponibles']:>10.1f} h"
            f"{fila['reservadas']:>10.1f} h{texto_de_ocupacion(fila['ocupacion']):>13}"
        )

    print("-" * 70)
    print(
        f"{'TOTAL CLINICA':<31}{reporte['disponibles']:>10.1f} h"
        f"{reporte['reservadas']:>10.1f} h{texto_de_ocupacion(reporte['ocupacion']):>13}"
    )

    for fila in reporte["filas"]:
        if fila["ocupacion"] is None:
            print(
                f"\nAviso: {fila['medico'].nombre_completo()} "
                "no tiene horas disponibles en el periodo seleccionado."
            )


def pantalla_ocupacion_agenda(clinica):
    """Pide el periodo y muestra la ocupación de la agenda. Solo está en el menú del administrador."""
    print("===== OCUPACIÓN DE AGENDA POR MÉDICO =====")

    while True:
        try:
            fecha_inicio = validar_fecha(input("Fecha de inicio (DD/MM/AAAA): "))
            fecha_fin = validar_fecha(input("Fecha de fin (DD/MM/AAAA): "))
            mostrar_reporte(clinica, fecha_inicio, fecha_fin)
            break
        except ValueError as error:
            print(error)

    input("Presione Enter para volver al menú.")
