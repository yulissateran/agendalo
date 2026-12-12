import sys

from agendalo.clinica import Clinica
from agendalo.hu01 import datos_ejemplo as datos_hu01
from agendalo.hu01.pantalla import pantalla_registrar_paciente
from agendalo.hu02 import datos_ejemplo as datos_hu02
from agendalo.hu02.pantalla import pantalla_registrar_medico
from agendalo.hu03 import datos_ejemplo as datos_hu03
from agendalo.hu03.pantalla import pantalla_reservar_cita
from agendalo.hu04 import datos_ejemplo as datos_hu04
from agendalo.hu04.pantalla import pantalla_reprogramar_cita
from agendalo.hu05 import datos_ejemplo as datos_hu05
from agendalo.hu05.pantalla import pantalla_cancelar_cita
from agendalo.hu06 import datos_ejemplo as datos_hu06
from agendalo.hu06.pantalla import pantalla_historial_paciente
from agendalo.hu07 import datos_ejemplo as datos_hu07
from agendalo.hu07.pantalla import pantalla_ocupacion_agenda
from agendalo.pruebas_de_citas import mostrar_pruebas as mostrar_pruebas_de_citas
from agendalo.reportable import Reportable

ERROR_OPCION_MENU = ">> Error: opción no válida. Elija un número del menú."

TEXTO_INICIO = """===== AGÉNDALO =====
1. Admisión
2. Médico
3. Administrador
0. Salir"""

TEXTO_MENU_ADMISION = """===== MENÚ ADMISIÓN =====
1. Registrar paciente
3. Reservar cita
4. Reprogramar cita
5. Cancelar cita
0. Volver al inicio"""

TEXTO_MENU_MEDICO = """===== MENÚ MÉDICO =====
6. Consultar historial del paciente
0. Volver al inicio"""

TEXTO_MENU_ADMINISTRADOR = """===== MENÚ ADMINISTRADOR =====
2. Registrar médico
7. Ocupación de agenda
0. Volver al inicio"""

MENU_ADMISION = {
    "1": pantalla_registrar_paciente,
    "3": pantalla_reservar_cita,
    "4": pantalla_reprogramar_cita,
    "5": pantalla_cancelar_cita,
}

MENU_MEDICO = {
    "6": pantalla_historial_paciente,
}

MENU_ADMINISTRADOR = {
    "2": pantalla_registrar_medico,
    "7": pantalla_ocupacion_agenda,
}


def mostrar_menu(texto_del_menu, menu, clinica):
    """Muestra el menú de un rol y abre la pantalla elegida, hasta que el usuario elija 0."""
    while True:
        print(texto_del_menu)
        opcion = input("Elija una opción: ").strip()

        if opcion == "0":
            return

        if opcion in menu:
            pantalla = menu[opcion]
            pantalla(clinica)
        else:
            print(ERROR_OPCION_MENU)


def cargar_datos_ejemplo(clinica):
    """Registra los datos de ejemplo de cada historia, en orden, sin mostrar nada en pantalla."""
    datos_hu02.cargar_datos_ejemplo(clinica)
    datos_hu03.cargar_datos_ejemplo(clinica)
    datos_hu04.cargar_datos_ejemplo(clinica)
    datos_hu05.cargar_datos_ejemplo(clinica)
    datos_hu06.cargar_datos_ejemplo(clinica)
    datos_hu07.cargar_datos_ejemplo(clinica)


def mostrar_pruebas(clinica):
    """Muestra la prueba automática de cada historia, en orden."""
    print("Prueba automática del sistema.")
    datos_hu01.mostrar_pruebas(clinica)
    datos_hu02.mostrar_pruebas(clinica)
    datos_hu03.mostrar_pruebas(clinica)
    datos_hu04.mostrar_pruebas(clinica)
    datos_hu05.mostrar_pruebas(clinica)
    datos_hu06.mostrar_pruebas(clinica)
    datos_hu07.mostrar_pruebas(clinica)
    mostrar_pruebas_de_citas(clinica)
    mostrar_personas(clinica)
    mostrar_reportes(clinica.medicos + clinica.citas)
    mostrar_interfaz_sin_objetos()


def mostrar_personas(clinica):
    """Polimorfismo: recorre médicos y pacientes en una sola lista y llama al mismo método describir()."""
    print("===== PERSONAS DE LA CLÍNICA (POLIMORFISMO) =====")
    for persona in clinica.listar_personas():
        print(f"- {persona.describir()}")


def mostrar_reportes(lista):
    """Polimorfismo por interfaz: recorre médicos y citas en una sola lista y llama al mismo método generar_reporte()."""
    print("===== REPORTES DE MÉDICOS Y CITAS (INTERFAZ REPORTABLE) =====")
    for objeto in lista:
        print(f"- {objeto.generar_reporte()}")


def mostrar_interfaz_sin_objetos():
    """Muestra que no se puede crear un objeto de la interfaz Reportable, porque solo tiene métodos abstractos."""
    print("Crear un objeto Reportable directamente:")
    try:
        Reportable()
    except TypeError:
        print(">> Error: Reportable es una interfaz; no se pueden crear objetos de ella.")


def principal():
    """Carga los datos de ejemplo y muestra la pantalla de inicio. Con --pruebas, solo muestra la prueba automática."""
    clinica = Clinica()
    cargar_datos_ejemplo(clinica)

    if "--pruebas" in sys.argv:
        mostrar_pruebas(clinica)
        return

    while True:
        print(TEXTO_INICIO)
        opcion = input("Elija su rol: ").strip()

        if opcion == "0":
            return
        elif opcion == "1":
            mostrar_menu(TEXTO_MENU_ADMISION, MENU_ADMISION, clinica)
        elif opcion == "2":
            mostrar_menu(TEXTO_MENU_MEDICO, MENU_MEDICO, clinica)
        elif opcion == "3":
            mostrar_menu(TEXTO_MENU_ADMINISTRADOR, MENU_ADMINISTRADOR, clinica)
        else:
            print(ERROR_OPCION_MENU)


if __name__ == "__main__":
    principal()






'''
ZONA DE PRUEBAS
Prueba automática del sistema.
===== HU01 REGISTRAR PACIENTE: DATOS DE EJEMPLO =====
----- Registro válido -----
>> Paciente registrado: Luz Paredes Ríos (DNI 48888888)
OK: hay un paciente más en la clínica
OK: se encuentra a Luz por su DNI
----- Casos rechazados -----
DNI con 4 dígitos:
>> Error: el DNI debe tener 8 dígitos numéricos. Intente de nuevo.
OK: el DNI de 4 dígitos se rechaza
Nombres vacíos:
>> Error: ingrese nombres y apellidos.
OK: los nombres vacíos se rechazan
Teléfono con 6 dígitos:
>> Error: el teléfono debe tener 9 dígitos numéricos.
OK: el teléfono de 6 dígitos se rechaza
Fecha de nacimiento 1995-05-05:
>> Error: la fecha debe tener el formato DD/MM/AAAA.
OK: la fecha mal escrita se rechaza
Fecha de nacimiento 01/01/2099:
>> Error: la fecha de nacimiento no puede ser futura.
OK: la fecha futura se rechaza
DNI 45678912, ya registrado:
>> Error: el DNI ya está registrado. Ingrese otro DNI.
OK: el DNI repetido se rechaza
OK: el DNI repetido no agrega pacientes
Paciente creado sin pasar por la pantalla, con DNI de 7 dígitos:
>> Error: el DNI debe tener 8 dígitos numéricos. Intente de nuevo.
OK: la clase Paciente rechaza el DNI de 7 dígitos
DNI de Luz cambiado después del registro:
>> Error: el DNI es de solo lectura. Sigue siendo 48888888.
OK: el DNI no se puede cambiar
OK: el DNI de Luz sigue igual
===== HU02 REGISTRAR MÉDICO: DATOS DE EJEMPLO =====
Médicos de ejemplo registrados:
- Dr. Luis Fernández Soto — Cardiología (CMP 054321) — 25.0 h por semana
- Dr. Ana Ríos Paredes — Pediatría (CMP 061234) — 13.5 h por semana
- Dr. Carmen Ruiz Paz — Medicina general (CMP 072345) — 25.0 h por semana
OK: hay 3 médicos registrados
OK: las horas por semana son 25, 13.5 y 25
----- Casos rechazados -----
CMP con 5 dígitos:
>> Error: el CMP debe tener 6 dígitos numéricos. Intente de nuevo.
OK: el CMP de 5 dígitos se rechaza
CMP ya registrado:
>> Error: el CMP ya está registrado. Ingrese otro CMP.
OK: el CMP repetido se rechaza
OK: el CMP repetido no agrega médicos
Nombres vacíos:
>> Error: ingrese nombres y apellidos.
OK: los nombres vacíos se rechazan
Especialidad 4:
>> Error: opción no válida. Elija un número de la lista.
OK: la especialidad 4 se rechaza
Días con la letra D:
>> Error: ingrese al menos un día (L M X J V S).
OK: el día D se rechaza
Hora 08:15:
>> Error: la hora debe tener el formato HH:MM, en :00 o :30.
OK: la hora 08:15 se rechaza
Hora de fin 07:00 con inicio 08:00:
>> Error: la hora de inicio debe ser menor que la hora de fin.
OK: la hora de fin antes del inicio se rechaza
Médico creado sin pasar por la pantalla, con hora de fin antes del inicio:
>> Error: la hora de inicio debe ser menor que la hora de fin.
OK: la clase Medico rechaza la hora de fin antes del inicio
CMP 054321 cambiado después del registro:
>> Error: el CMP es de solo lectura. Sigue siendo 054321.
OK: el CMP no se puede cambiar
OK: el CMP de Luis sigue igual
===== HU03 RESERVAR CITA: DATOS DE EJEMPLO =====
Pacientes de ejemplo registrados:
- Ana María Quispe Rojas (DNI 45678912)
- Jorge Salas Medina (DNI 41234567)
- Rosa Lara Díaz (DNI 47777777)
- Pedro Quispe Lara (DNI 43333333)
- Luz Paredes Ríos (DNI 48888888)
Citas de ejemplo:
- C0001: 15/12/2026 09:00 — Dr. Luis Fernández Soto — Ana María Quispe Rojas (Reservada)
- C0002: 15/12/2026 10:00 — Dr. Luis Fernández Soto — Jorge Salas Medina (Reservada)
- C0003: 15/12/2026 14:00 — Dr. Ana Ríos Paredes — Jorge Salas Medina (Cancelada)
- C0004: 15/12/2026 15:00 — Dr. Ana Ríos Paredes — Ana María Quispe Rojas (Reservada)
----- Reserva válida -----
>> Cita reservada. Código: C0005
   15/12/2026 16:00 — Dr. Carmen Ruiz Paz
----- Casos rechazados -----
DNI con 4 dígitos:
>> Error: el DNI debe tener 8 dígitos numéricos. Intente de nuevo.
DNI no registrado (99999999):
>> Error: paciente no encontrado. Verifique el DNI.
Fecha 2026-11-25:
>> Error: la fecha debe tener el formato DD/MM/AAAA.
Fecha 01/01/2020:
>> Error: la fecha ya pasó.
Dr. Luis un sábado:
>> Error: el médico no atiende ese día.
Dr. Luis a las 15:00:
>> Error: la hora está fuera del horario del médico (08:00 a 13:00).
Dr. Luis a las 09:00, ya ocupado por C0001:
>> Error: horario ocupado. Elija uno de los horarios libres.
Ana María con la Dra. Carmen a las 15:00, pero ya tiene C0004 a esa hora:
>> Error: el paciente ya tiene una cita a esa hora.
===== HU04 REPROGRAMAR CITA: DATOS DE EJEMPLO =====
----- Reprogramación válida -----
C0002 de 15/12/2026 10:00 a 15/12/2026 11:00:
>> Cita C0002 reprogramada.
----- Casos rechazados -----
Código C9999:
>> Error: cita no encontrada.
C0003, que está Cancelada:
>> Error: solo se reprograman citas en estado "Reservada".
C0001 a las 11:00, ya ocupado por C0002:
>> Error: horario ocupado. Elija uno de los horarios libres.
Citas después de reprogramar:
- C0001: 15/12/2026 09:00 — Dr. Luis Fernández Soto — Ana María Quispe Rojas (Reservada)
- C0002: 15/12/2026 11:00 — Dr. Luis Fernández Soto — Jorge Salas Medina (Reservada)
- C0003: 15/12/2026 14:00 — Dr. Ana Ríos Paredes — Jorge Salas Medina (Cancelada)
- C0004: 15/12/2026 15:00 — Dr. Ana Ríos Paredes — Ana María Quispe Rojas (Reservada)
- C0005: 15/12/2026 16:00 — Dr. Carmen Ruiz Paz — Jorge Salas Medina (Reservada)
===== HU05 CANCELAR CITA: DATOS DE EJEMPLO =====
----- Cancelación válida -----
>> Cita C0001 cancelada. El horario quedó libre.
El horario de C0001 se puede reservar otra vez:
>> Cita reservada. Código: C0006
   15/12/2026 09:00 — Dr. Luis Fernández Soto
----- Casos rechazados -----
Código C9999:
>> Error: cita no encontrada.
C0001 otra vez, que ya está Cancelada:
>> Error: solo se cancelan citas en estado "Reservada".
Citas después de cancelar:
- C0001: 15/12/2026 09:00 — Dr. Luis Fernández Soto — Ana María Quispe Rojas (Cancelada)
- C0002: 15/12/2026 11:00 — Dr. Luis Fernández Soto — Jorge Salas Medina (Reservada)
- C0003: 15/12/2026 14:00 — Dr. Ana Ríos Paredes — Jorge Salas Medina (Cancelada)
- C0004: 15/12/2026 15:00 — Dr. Ana Ríos Paredes — Ana María Quispe Rojas (Reservada)
- C0005: 15/12/2026 16:00 — Dr. Carmen Ruiz Paz — Jorge Salas Medina (Reservada)
- C0006: 15/12/2026 09:00 — Dr. Luis Fernández Soto — Jorge Salas Medina (Reservada)
===== HU06 CONSULTAR HISTORIAL DEL PACIENTE: DATOS DE EJEMPLO =====
----- Historial válido -----
Se reserva C0007 a las 08:00, después de las otras citas; el historial la muestra primero.
DNI 45678912:
>> Paciente: Ana María Quispe Rojas — 36 años
Fecha       Hora   Médico                   Especialidad      Estado
15/12/2026  08:00  Luis Fernández Soto      Cardiología       Reservada
15/12/2026  09:00  Luis Fernández Soto      Cardiología       Cancelada
15/12/2026  15:00  Ana Ríos Paredes         Pediatría         Reservada
Total de citas: 3
Resumen: 3 citas | Reservadas: 2 | Atendidas: 0 | Canceladas: 1
Tasa de cancelación: 33.3 %
OK: el historial tiene 3 citas
OK: las citas van de la más antigua a la más reciente
OK: muestra citas de todos los estados
OK: el resumen cuenta 1 cancelada
OK: la tasa de cancelación es 33.3 %
----- Casos rechazados -----
DNI con 4 dígitos:
>> Error: el DNI debe tener 8 dígitos numéricos. Intente de nuevo.
OK: el DNI de 4 dígitos se rechaza
DNI no registrado (99999999):
>> Error: paciente no encontrado. Verifique el DNI.
OK: el DNI 99999999 no encuentra a nadie
DNI 47777777, paciente sin citas:
>> Paciente: Rosa Lara Díaz — 25 años
>> El paciente no tiene citas registradas.
OK: Rosa no tiene citas
OK: sin citas, la tasa de cancelación es 0
----- Búsqueda por nombre -----
Nombre "salas" (un resultado):
- Jorge Salas Medina (DNI 41234567)
OK: "salas" encuentra a un paciente
Nombre "QUISPE" (varios resultados, sin distinguir mayúsculas):
- Ana María Quispe Rojas (DNI 45678912)
- Pedro Quispe Lara (DNI 43333333)
OK: "QUISPE" encuentra a dos pacientes
Nombre "Gómez" (ningún resultado):
>> Error: ningún paciente coincide con ese nombre.
OK: "Gómez" no encuentra a nadie
===== HU07 OCUPACIÓN DE AGENDA: DATOS DE EJEMPLO =====
----- Ejemplo del TB1, en la semana del próximo lunes -----

===== CLINICA DIVINO NINO JESUS =====
       OCUPACION DE AGENDA POR MEDICO
Periodo: 14/12/2026 al 20/12/2026

Medico                           Disponibles   Reservadas    Ocupacion
----------------------------------------------------------------------
Luis Fernández Soto                  25.0 h      15.0 h       60.0 %
Carmen Ruiz Paz                      12.0 h      10.0 h       83.3 %
----------------------------------------------------------------------
TOTAL CLINICA                        37.0 h      25.0 h       67.6 %
OK: Luis tiene 25 h disponibles y 15 h reservadas
OK: la ocupación de Luis es 60.0 %
OK: Carmen tiene 12 h disponibles y 10 h reservadas
OK: la ocupación de Carmen es 83.3 %
OK: la clínica tiene 37 h disponibles y 25 h reservadas
OK: la ocupación de la clínica es 67.6 %
OK: hay una cita cancelada y no suma a las 15 h de Luis
----- Casos rechazados -----
Fecha 2026-11-23:
>> Error: la fecha debe tener el formato DD/MM/AAAA.
OK: la fecha mal escrita se rechaza
Fecha de inicio después de la fecha de fin:
>> Error: la fecha de inicio debe ser menor o igual que la fecha de fin.
OK: el rango invertido se rechaza
Un domingo, día en que ningún médico atiende:

===== CLINICA DIVINO NINO JESUS =====
       OCUPACION DE AGENDA POR MEDICO
Periodo: 20/12/2026 al 20/12/2026

Medico                           Disponibles   Reservadas    Ocupacion
----------------------------------------------------------------------
Luis Fernández Soto                   0.0 h       0.0 h   Sin agenda
Ana Ríos Paredes                      0.0 h       0.0 h   Sin agenda
Carmen Ruiz Paz                       0.0 h       0.0 h   Sin agenda
----------------------------------------------------------------------
TOTAL CLINICA                         0.0 h       0.0 h   Sin agenda

Aviso: Luis Fernández Soto no tiene horas disponibles en el periodo seleccionado.

Aviso: Ana Ríos Paredes no tiene horas disponibles en el periodo seleccionado.

Aviso: Carmen Ruiz Paz no tiene horas disponibles en el periodo seleccionado.
OK: sin agenda, la clínica no tiene horas disponibles
OK: sin agenda, no se calcula la ocupación
===== ESTADOS DE LAS CITAS: PRUEBAS DE DOMINIO =====
----- Una cita Atendida sigue bloqueando su horario -----
C0008 de Luz con la Dra. Carmen a las 17:00, marcada como Atendida.
OK: la cita pasó de Reservada a Atendida
Jorge con la Dra. Carmen a las 17:00:
>> Error: horario ocupado. Elija uno de los horarios libres.
OK: el horario de una cita Atendida sigue ocupado para el médico
Luz con la Dra. Ana Ríos a las 17:00:
>> Error: el paciente ya tiene una cita a esa hora.
OK: el horario de una cita Atendida sigue ocupado para el paciente
OK: los rechazos no agregan citas
----- Transiciones de estado -----
C0008 Atendida no se puede cancelar:
>> Error: la cita ya no está en estado "Reservada"; no se puede cambiar.
OK: se rechaza cancelar en una cita Atendida
OK: la cita sigue Atendida
C0008 Atendida no se puede reprogramar:
>> Error: la cita ya no está en estado "Reservada"; no se puede cambiar.
OK: se rechaza reprogramar en una cita Atendida
OK: la cita sigue Atendida
C0008 Atendida no se puede atender otra vez:
>> Error: la cita ya no está en estado "Reservada"; no se puede cambiar.
OK: se rechaza atender en una cita Atendida
OK: la cita sigue Atendida
C0003 Cancelada no se puede atender:
>> Error: la cita ya no está en estado "Reservada"; no se puede cambiar.
OK: se rechaza atender en una cita Cancelada
OK: la cita sigue Cancelada
El estado de C0008 no se cambia por fuera de la clase:
>> Error: el estado es de solo lectura. Sigue siendo Atendida.
OK: el estado no se puede asignar directamente
La fecha de C0008 no se cambia por fuera de la clase:
>> Error: la fecha es de solo lectura; solo cambia con reprogramar(). Sigue siendo 17:00.
OK: la fecha no se puede asignar directamente
OK: la cita conserva su hora
----- Una verificación que no se cumple detiene la prueba -----
FALLA: la cita está Reservada. Se esperaba: Reservada. Se obtuvo: Atendida.
===== PERSONAS DE LA CLÍNICA (POLIMORFISMO) =====
- Dr. Luis Fernández Soto — Cardiología
- Dr. Ana Ríos Paredes — Pediatría
- Dr. Carmen Ruiz Paz — Medicina general
- Ana María Quispe Rojas (DNI 45678912)
- Jorge Salas Medina (DNI 41234567)
- Rosa Lara Díaz (DNI 47777777)
- Pedro Quispe Lara (DNI 43333333)
- Luz Paredes Ríos (DNI 48888888)
===== REPORTES DE MÉDICOS Y CITAS (INTERFAZ REPORTABLE) =====
- Médico Luis Fernández Soto | Cardiología | 25.0 h por semana
- Médico Ana Ríos Paredes | Pediatría | 13.5 h por semana
- Médico Carmen Ruiz Paz | Medicina general | 25.0 h por semana
- Cita C0001 | 15/12/2026 09:00 | Ana María Quispe Rojas | Dr. Luis Fernández Soto | Cancelada
- Cita C0002 | 15/12/2026 11:00 | Jorge Salas Medina | Dr. Luis Fernández Soto | Reservada
- Cita C0003 | 15/12/2026 14:00 | Jorge Salas Medina | Dr. Ana Ríos Paredes | Cancelada
- Cita C0004 | 15/12/2026 15:00 | Ana María Quispe Rojas | Dr. Ana Ríos Paredes | Reservada
- Cita C0005 | 15/12/2026 16:00 | Jorge Salas Medina | Dr. Carmen Ruiz Paz | Reservada
- Cita C0006 | 15/12/2026 09:00 | Jorge Salas Medina | Dr. Luis Fernández Soto | Reservada
- Cita C0007 | 15/12/2026 08:00 | Ana María Quispe Rojas | Dr. Luis Fernández Soto | Reservada
- Cita C0008 | 15/12/2026 17:00 | Luz Paredes Ríos | Dr. Carmen Ruiz Paz | Atendida
Crear un objeto Reportable directamente:
>> Error: Reportable es una interfaz; no se pueden crear objetos de ella.
'''
