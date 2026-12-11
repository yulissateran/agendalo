from agendalo.excepciones import DatoInvalidoError
from agendalo.reportable import Reportable

RESERVADA = "Reservada"
CANCELADA = "Cancelada"
ATENDIDA = "Atendida"

MINUTOS_POR_CITA = 30

ERROR_TRANSICION_NO_PERMITIDA = '>> Error: la cita ya no está en estado "Reservada"; no se puede cambiar.'


class Cita(Reportable):
    """Una cita de un paciente con un médico, en una fecha y hora.

    Relaciones: se asocia con un médico y un paciente (los usa, pero no es su dueña).
    Transiciones permitidas: Reservada → Cancelada, Reservada → Atendida y Reservada → Reservada con otra fecha.
    """

    def __init__(self, codigo, paciente, medico, fecha_hora):
        self.__codigo = codigo
        self.__paciente = paciente
        self.__medico = medico
        self.__fecha_hora = fecha_hora
        self.__estado = RESERVADA

    @property
    def codigo(self):
        """Devuelve el código de la cita, por ejemplo C0001."""
        return self.__codigo

    @property
    def paciente(self):
        """Devuelve el paciente de la cita."""
        return self.__paciente

    @property
    def medico(self):
        """Devuelve el médico de la cita."""
        return self.__medico

    @property
    def fecha_hora(self):
        """Devuelve la fecha y hora. Es de solo lectura: cambia solo con reprogramar()."""
        return self.__fecha_hora

    @property
    def estado(self):
        """Devuelve el estado de la cita. Es de solo lectura: cambia solo con cancelar(), reprogramar() o atender()."""
        return self.__estado

    def ocupa_horario(self):
        """Dice si la cita bloquea el horario del médico y del paciente: solo las Reservadas y las Atendidas lo hacen."""
        return self.__estado == RESERVADA or self.__estado == ATENDIDA

    def revisar_que_este_reservada(self):
        """Lanza DatoInvalidoError si la cita no está Reservada, porque solo desde ese estado se puede cambiar."""
        if self.__estado != RESERVADA:
            raise DatoInvalidoError(ERROR_TRANSICION_NO_PERMITIDA)

    def cancelar(self):
        """Transición Reservada → Cancelada."""
        self.revisar_que_este_reservada()
        self.__estado = CANCELADA

    def reprogramar(self, nueva_fecha_hora):
        """Transición Reservada → Reservada, con otra fecha y hora."""
        self.revisar_que_este_reservada()
        self.__fecha_hora = nueva_fecha_hora

    def atender(self):
        """Transición Reservada → Atendida. Todavía no tiene pantalla: la usarán HU08 y las pruebas."""
        self.revisar_que_este_reservada()
        self.__estado = ATENDIDA

    def describir(self):
        """Devuelve, por ejemplo: 25/11/2026 09:30 — Dr. Luis Fernández Soto."""
        fecha_y_hora = self.fecha_hora.strftime("%d/%m/%Y %H:%M")
        return f"{fecha_y_hora} — Dr. {self.medico.nombre_completo()}"

    def generar_reporte(self):
        """Devuelve, por ejemplo: Cita C0001 | 25/11/2026 09:30 | Ana María Quispe Rojas | Dr. Luis Fernández Soto | Reservada."""
        fecha_y_hora = self.fecha_hora.strftime("%d/%m/%Y %H:%M")
        paciente = self.paciente.nombre_completo()
        medico = self.medico.nombre_completo()
        return f"Cita {self.codigo} | {fecha_y_hora} | {paciente} | Dr. {medico} | {self.estado}"
