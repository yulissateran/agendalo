from datetime import date, datetime, time, timedelta

from agendalo.cita import CANCELADA
from agendalo.clinica import ERROR_RANGO_INVERTIDO, Clinica
from agendalo.hu02.datos_ejemplo import crear_medico_ejemplo
from agendalo.hu07.pantalla import mostrar_reporte
from agendalo.paciente import Paciente
from agendalo.validaciones import validar_fecha
from agendalo.verificacion import verificar


def proximo_lunes():
    """Devuelve la fecha del próximo lunes, para que las citas del ejemplo del TB1 nunca queden en el pasado."""
    fecha = date.today() + timedelta(days=1)
    while fecha.weekday() != 0:
        fecha = fecha + timedelta(days=1)

    return fecha


def crear_clinica_tb1():
    """Arma una clínica aparte con el ejemplo del TB1 (pantalla P07), movido a la semana del próximo lunes.

    Es una clínica aparte porque la Carmen del TB1 atiende L M X de 14:00 a 18:00 (12 h por semana),
    distinta de la Carmen de HU03, y porque el total de la clínica del TB1 solo cuenta a estos dos médicos.
    Devuelve la clínica y el lunes y el domingo de esa semana.
    """
    clinica = Clinica()
    luis = crear_medico_ejemplo("054321", "Luis", "Fernández Soto", "2", "L M X J V", "08:00", "13:00")
    clinica.registrar_medico(luis)
    carmen = crear_medico_ejemplo("065432", "Carmen", "Ruiz Paz", "1", "L M X", "14:00", "18:00")
    clinica.registrar_medico(carmen)

    ana_maria = Paciente("45678912", "Ana María", "Quispe Rojas", "987654321", date(1990, 3, 14))
    clinica.registrar_paciente(ana_maria)
    jorge = Paciente("41234567", "Jorge", "Salas Medina", "912345678", date(1985, 8, 2))
    clinica.registrar_paciente(jorge)

    lunes = proximo_lunes()

    # 30 citas Reservadas de Luis, 6 por día de lunes a viernes, de 08:00 a 10:30: 30 × 0.5 h = 15 h.
    for numero in range(30):
        dia = lunes + timedelta(days=numero % 5)
        hora = datetime.combine(dia, time(8, 0)) + timedelta(minutes=30 * (numero // 5))
        clinica.reservar_cita(ana_maria, luis, hora)

    # 20 citas de Carmen, de lunes a miércoles desde las 14:00, la mitad Atendidas: 20 × 0.5 h = 10 h.
    for numero in range(20):
        dia = lunes + timedelta(days=numero % 3)
        hora = datetime.combine(dia, time(14, 0)) + timedelta(minutes=30 * (numero // 3))
        cita = clinica.reservar_cita(jorge, carmen, hora)
        if numero % 2 == 0:
            cita.atender()

    # Una cita cancelada de Luis: no suma horas reservadas.
    cancelada = clinica.reservar_cita(jorge, luis, datetime.combine(lunes + timedelta(days=1), time(11, 0)))
    clinica.cancelar_cita(cancelada)

    return clinica, lunes, lunes + timedelta(days=6)


def cargar_datos_ejemplo(clinica):
    """HU07 usa los médicos y las citas de HU02 a HU06, así que no registra nada nuevo.

    El ejemplo del TB1 se arma en una clínica aparte, en mostrar_pruebas().
    """
    return


def mostrar_pruebas(clinica):
    """Reproduce el ejemplo del TB1 y muestra un caso rechazado por cada regla de HU07, con verificaciones."""
    print("===== HU07 OCUPACIÓN DE AGENDA: DATOS DE EJEMPLO =====")

    print("----- Ejemplo del TB1, en la semana del próximo lunes -----")
    clinica_tb1, lunes, domingo = crear_clinica_tb1()
    mostrar_reporte(clinica_tb1, lunes, domingo)

    reporte = clinica_tb1.ocupacion_de_agenda(lunes, domingo)
    luis = reporte["filas"][0]
    carmen = reporte["filas"][1]
    verificar("Luis tiene 25 h disponibles y 15 h reservadas", [luis["disponibles"], luis["reservadas"]], [25.0, 15.0])
    verificar("la ocupación de Luis es 60.0 %", round(luis["ocupacion"], 1), 60.0)
    verificar("Carmen tiene 12 h disponibles y 10 h reservadas", [carmen["disponibles"], carmen["reservadas"]], [12.0, 10.0])
    verificar("la ocupación de Carmen es 83.3 %", round(carmen["ocupacion"], 1), 83.3)
    verificar("la clínica tiene 37 h disponibles y 25 h reservadas", [reporte["disponibles"], reporte["reservadas"]], [37.0, 25.0])
    verificar("la ocupación de la clínica es 67.6 %", round(reporte["ocupacion"], 1), 67.6)
    canceladas = 0
    for cita in clinica_tb1.citas:
        if cita.estado == CANCELADA:
            canceladas = canceladas + 1
    verificar("hay una cita cancelada y no suma a las 15 h de Luis", canceladas, 1)

    print("----- Casos rechazados -----")

    print("Fecha 2026-11-23:")
    try:
        validar_fecha("2026-11-23")
        obtenido = "sin error"
    except ValueError as error:
        obtenido = str(error)
        print(error)
    verificar("la fecha mal escrita se rechaza", obtenido, ">> Error: la fecha debe tener el formato DD/MM/AAAA.")

    print("Fecha de inicio después de la fecha de fin:")
    try:
        clinica.ocupacion_de_agenda(domingo, lunes)
        obtenido = "sin error"
    except ValueError as error:
        obtenido = str(error)
        print(error)
    verificar("el rango invertido se rechaza", obtenido, ERROR_RANGO_INVERTIDO)

    print("Un domingo, día en que ningún médico atiende:")
    mostrar_reporte(clinica, domingo, domingo)
    reporte = clinica.ocupacion_de_agenda(domingo, domingo)
    verificar("sin agenda, la clínica no tiene horas disponibles", reporte["disponibles"], 0)
    verificar("sin agenda, no se calcula la ocupación", reporte["ocupacion"], None)
