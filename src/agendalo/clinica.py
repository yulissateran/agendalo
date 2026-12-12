from datetime import date, datetime

from agendalo.cita import ATENDIDA, CANCELADA, MINUTOS_POR_CITA, RESERVADA, Cita
from agendalo.excepciones import RegistroDuplicadoError

ERROR_CMP_REPETIDO = ">> Error: el CMP ya está registrado. Ingrese otro CMP."
ERROR_DNI_REPETIDO = ">> Error: el DNI ya está registrado. Ingrese otro DNI."
ERROR_PACIENTE_NO_ENCONTRADO = ">> Error: paciente no encontrado. Verifique el DNI."
ERROR_SIN_COINCIDENCIAS = ">> Error: ningún paciente coincide con ese nombre."
ERROR_CITA_NO_ENCONTRADA = ">> Error: cita no encontrada."
ERROR_FECHA_PASADA = ">> Error: la fecha ya pasó."
ERROR_DIA_SIN_ATENCION = ">> Error: el médico no atiende ese día."
ERROR_SIN_HORARIOS_LIBRES = ">> Error: el médico no tiene horarios libres ese día. Elija otra fecha."
ERROR_HORARIO_OCUPADO = ">> Error: horario ocupado. Elija uno de los horarios libres."
ERROR_PACIENTE_OCUPADO = ">> Error: el paciente ya tiene una cita a esa hora."
ERROR_REPROGRAMAR_NO_RESERVADA = '>> Error: solo se reprograman citas en estado "Reservada".'
ERROR_CANCELAR_NO_RESERVADA = '>> Error: solo se cancelan citas en estado "Reservada".'
ERROR_SIN_CITAS = ">> El paciente no tiene citas registradas."
ERROR_RANGO_INVERTIDO = ">> Error: la fecha de inicio debe ser menor o igual que la fecha de fin."
ERROR_SOLO_MEDICO = ">> Error: solo el rol Médico puede consultar el historial del paciente."

ROL_MEDICO = "Médico"


class Clinica:
    """Guarda en memoria los médicos, los pacientes y las citas.

    Relaciones: agrega médicos y pacientes (se crean fuera y se registran aquí) y compone las citas (solo reservar_cita las crea).
    """

    def __init__(self):
        self.medicos = []
        self.pacientes = []
        self.citas = []

    def registrar_medico(self, medico):
        """Agrega el médico a la lista, si su CMP todavía está libre."""
        if self.buscar_medico(medico.cmp) is not None:
            raise RegistroDuplicadoError(ERROR_CMP_REPETIDO)

        self.medicos.append(medico)

    def buscar_medico(self, cmp):
        """Devuelve el médico con ese CMP, o None si nadie lo tiene."""
        for medico in self.medicos:
            if medico.cmp == cmp:
                return medico

        return None

    def registrar_paciente(self, paciente):
        """Agrega el paciente a la lista, si su DNI todavía está libre."""
        if self.buscar_paciente(paciente.dni) is not None:
            raise RegistroDuplicadoError(ERROR_DNI_REPETIDO)

        self.pacientes.append(paciente)

    def buscar_paciente(self, dni):
        """Devuelve el paciente con ese DNI, o None si nadie lo tiene."""
        for paciente in self.pacientes:
            if paciente.dni == dni:
                return paciente

        return None

    def buscar_pacientes_por_nombre(self, texto):
        """Devuelve la lista de pacientes cuyos nombres o apellidos contienen el texto, sin distinguir mayúsculas."""
        buscado = texto.strip().lower()
        encontrados = []
        for paciente in self.pacientes:
            if buscado in paciente.nombre_completo().lower():
                encontrados.append(paciente)

        return encontrados

    def listar_personas(self):
        """Devuelve médicos y pacientes en una sola lista de Persona."""
        return self.medicos + self.pacientes

    def historial_del_paciente(self, paciente):
        """Devuelve todas las citas del paciente, de cualquier estado, de la más antigua a la más reciente."""
        historial = []
        for cita in self.citas:
            if cita.paciente is paciente:
                posicion = 0
                while posicion < len(historial) and historial[posicion].fecha_hora <= cita.fecha_hora:
                    posicion = posicion + 1
                historial.insert(posicion, cita)

        return historial

    def resumen_del_historial(self, paciente):
        """Cálculo: cuenta las citas del paciente por estado y su tasa de cancelación = canceladas ÷ total × 100."""
        reservadas = 0
        atendidas = 0
        canceladas = 0
        for cita in self.historial_del_paciente(paciente):
            if cita.estado == RESERVADA:
                reservadas = reservadas + 1
            elif cita.estado == ATENDIDA:
                atendidas = atendidas + 1
            elif cita.estado == CANCELADA:
                canceladas = canceladas + 1

        total = reservadas + atendidas + canceladas
        tasa_cancelacion = 0
        if total > 0:
            tasa_cancelacion = canceladas / total * 100

        return {
            "total": total,
            "reservadas": reservadas,
            "atendidas": atendidas,
            "canceladas": canceladas,
            "tasa_cancelacion": tasa_cancelacion,
        }

    def consultar_historial(self, dni, rol):
        """Devuelve el paciente, su historial y su resumen, solo si el rol es Médico. Lanza PermissionError si no lo es."""
        if rol != ROL_MEDICO:
            raise PermissionError(ERROR_SOLO_MEDICO)

        paciente = self.buscar_paciente(dni)
        if paciente is None:
            raise ValueError(ERROR_PACIENTE_NO_ENCONTRADO)

        return paciente, self.historial_del_paciente(paciente), self.resumen_del_historial(paciente)

    def buscar_cita(self, codigo):
        """Devuelve la cita con ese código, o None si no existe."""
        for cita in self.citas:
            if cita.codigo == codigo:
                return cita

        return None

    def medico_ocupado(self, medico, fecha_hora, cita_a_ignorar=None):
        """Dice si el médico ya tiene una cita no cancelada (Reservada o Atendida) en esa fecha y hora."""
        for cita in self.citas:
            if cita is cita_a_ignorar:
                continue
            if cita.ocupa_horario() and cita.medico is medico and cita.fecha_hora == fecha_hora:
                return True

        return False

    def paciente_ocupado(self, paciente, fecha_hora, cita_a_ignorar=None):
        """Dice si el paciente ya tiene una cita no cancelada (Reservada o Atendida) en esa fecha y hora."""
        for cita in self.citas:
            if cita is cita_a_ignorar:
                continue
            if cita.ocupa_horario() and cita.paciente is paciente and cita.fecha_hora == fecha_hora:
                return True

        return False

    def horarios_libres(self, medico, fecha, cita_a_ignorar=None):
        """Devuelve las horas del médico en esa fecha que todavía no pasaron y no tienen cita."""
        ahora = datetime.now()
        libres = []
        for hora in medico.horarios_del_dia(fecha):
            fecha_hora = datetime.combine(fecha, hora)
            if fecha_hora > ahora and not self.medico_ocupado(medico, fecha_hora, cita_a_ignorar):
                libres.append(hora)

        return libres

    def validar_fecha_de_cita(self, medico, fecha):
        """Revisa que la fecha no haya pasado y que el médico atienda ese día."""
        if fecha < date.today():
            raise ValueError(ERROR_FECHA_PASADA)

        if len(medico.horarios_del_dia(fecha)) == 0:
            raise ValueError(ERROR_DIA_SIN_ATENCION)

    def validar_disponibilidad(self, paciente, medico, fecha_hora, cita_a_ignorar=None):
        """Revisa todas las reglas para reservar o reprogramar una cita. Lanza ValueError si alguna falla."""
        if fecha_hora <= datetime.now():
            raise ValueError(ERROR_FECHA_PASADA)

        horarios = medico.horarios_del_dia(fecha_hora.date())
        if len(horarios) == 0:
            raise ValueError(ERROR_DIA_SIN_ATENCION)

        if fecha_hora.time() not in horarios:
            raise ValueError(f">> Error: la hora está fuera del horario del médico ({medico.horario_en_texto()}).")

        if self.medico_ocupado(medico, fecha_hora, cita_a_ignorar):
            raise ValueError(ERROR_HORARIO_OCUPADO)

        if self.paciente_ocupado(paciente, fecha_hora, cita_a_ignorar):
            raise ValueError(ERROR_PACIENTE_OCUPADO)

    def reservar_cita(self, paciente, medico, fecha_hora):
        """Crea una cita reservada con un código nuevo y la devuelve."""
        self.validar_disponibilidad(paciente, medico, fecha_hora)

        numero = len(self.citas) + 1
        codigo = "C" + str(numero).zfill(4)
        cita = Cita(codigo, paciente, medico, fecha_hora)
        self.citas.append(cita)
        return cita

    def reprogramar_cita(self, cita, nueva_fecha_hora):
        """Cambia la fecha y hora de una cita reservada, con las mismas reglas de una reserva."""
        if cita.estado != RESERVADA:
            raise ValueError(ERROR_REPROGRAMAR_NO_RESERVADA)

        self.validar_disponibilidad(cita.paciente, cita.medico, nueva_fecha_hora, cita)
        cita.reprogramar(nueva_fecha_hora)

    def cancelar_cita(self, cita):
        """Marca la cita como cancelada. No la borra y su horario queda libre."""
        if cita.estado != RESERVADA:
            raise ValueError(ERROR_CANCELAR_NO_RESERVADA)

        cita.cancelar()

    def horas_reservadas(self, medico, fecha_inicio, fecha_fin):
        """Cálculo: horas reservadas = citas del médico que ocupan horario (Reservadas o Atendidas) en el periodo × 0.5 h."""
        cantidad = 0
        for cita in self.citas:
            fecha = cita.fecha_hora.date()
            if cita.medico is medico and cita.ocupa_horario() and fecha_inicio <= fecha <= fecha_fin:
                cantidad = cantidad + 1

        return cantidad * MINUTOS_POR_CITA / 60

    def ocupacion_de_agenda(self, fecha_inicio, fecha_fin):
        """Cálculo HU07: por médico y para toda la clínica, ocupación = horas reservadas ÷ horas disponibles × 100.

        Devuelve un diccionario con una fila por médico y los totales. La ocupación es None si no hay horas disponibles.
        """
        if fecha_inicio > fecha_fin:
            raise ValueError(ERROR_RANGO_INVERTIDO)

        filas = []
        total_disponibles = 0
        total_reservadas = 0
        for medico in self.medicos:
            disponibles = medico.horas_disponibles(fecha_inicio, fecha_fin)
            reservadas = self.horas_reservadas(medico, fecha_inicio, fecha_fin)
            filas.append({
                "medico": medico,
                "disponibles": disponibles,
                "reservadas": reservadas,
                "ocupacion": calcular_porcentaje(reservadas, disponibles),
            })
            total_disponibles = total_disponibles + disponibles
            total_reservadas = total_reservadas + reservadas

        return {
            "filas": filas,
            "disponibles": total_disponibles,
            "reservadas": total_reservadas,
            "ocupacion": calcular_porcentaje(total_reservadas, total_disponibles),
        }


def calcular_porcentaje(parte, total):
    """Devuelve parte ÷ total × 100, o None si el total es 0."""
    if total == 0:
        return None

    return parte / total * 100
