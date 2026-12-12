"""Pruebas automáticas de Víctor (prueba_completa.py), adaptadas al paquete agendalo."""

import unittest
from datetime import date, datetime, time, timedelta

from agendalo.clinica import Clinica
from agendalo.hu07.datos_ejemplo import crear_clinica_tb1
from agendalo.medico import Medico
from agendalo.paciente import Paciente


class PruebasSistemaClinica(unittest.TestCase):
    def setUp(self):
        self.s = Clinica()
        self.paciente = Paciente("12345678", "Ana María", "Quispe Rojas", "956123478", date(1988, 7, 22))
        self.s.registrar_paciente(self.paciente)
        self.medico = Medico("054321", "Luis", "Fernández Soto", "Cardiología",
                             "L M X J V", time(8, 0), time(13, 0))
        self.s.registrar_medico(self.medico)
        # Próximo jueves, siempre después de hoy: el paquete rechaza fechas y horas que ya pasaron.
        self.fecha_laboral = date.today() + timedelta(days=1)
        while self.fecha_laboral.weekday() != 3:
            self.fecha_laboral += timedelta(days=1)

    def a_las(self, fecha, hora, minuto=0):
        return datetime.combine(fecha, time(hora, minuto))

    def test_hu01_registro_y_dni_duplicado(self):
        self.assertIs(self.s.buscar_paciente("12345678"), self.paciente)
        with self.assertRaisesRegex(ValueError, "ya está registrado"):
            self.s.registrar_paciente(Paciente("12345678", "Otro", "Paciente", "987654321", date(1990, 1, 1)))

    def test_hu02_registro_medico_y_cmp_duplicado(self):
        self.assertIs(self.s.buscar_medico("054321"), self.medico)
        with self.assertRaisesRegex(ValueError, "CMP ya está registrado"):
            self.s.registrar_medico(Medico("054321", "Otro", "Médico", "Pediatría", "L", time(9, 0), time(12, 0)))

    def test_hu03_reserva_y_bloqueo_de_cruce(self):
        cita = self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        self.assertEqual(cita.estado, "Reservada")
        with self.assertRaisesRegex(ValueError, "horario ocupado"):
            self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))

    def test_hu04_reprogramacion(self):
        cita = self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        nueva = self.fecha_laboral + timedelta(days=1)
        # Buscar siguiente día de atención (viernes).
        if not self.medico.atiende_el(nueva):
            nueva += timedelta(days=1)
        self.s.reprogramar_cita(cita, self.a_las(nueva, 10))
        self.assertEqual(cita.fecha_hora.date(), nueva)
        self.assertEqual(cita.fecha_hora.time(), time(10, 0))

    def test_hu05_cancelacion_libera_horario(self):
        cita = self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        self.s.cancelar_cita(cita)
        self.assertEqual(cita.estado, "Cancelada")
        # La cita queda almacenada, pero su bloque puede reservarse de nuevo.
        otra = self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        self.assertNotEqual(cita.codigo, otra.codigo)

    def test_hu06_historial_solo_medico(self):
        self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        paciente, citas, resumen = self.s.consultar_historial("12345678", "Médico")
        self.assertEqual(paciente.dni, "12345678")
        self.assertEqual(resumen["total"], 1)
        with self.assertRaises(PermissionError):
            self.s.consultar_historial("12345678", "Admisión")

    def test_hu07_ocupacion(self):
        # Agenda de 5 h en cada día laborable del periodo, y una cita de 0.5 h.
        self.s.reservar_cita(self.paciente, self.medico, self.a_las(self.fecha_laboral, 9))
        reporte = self.s.ocupacion_de_agenda(self.fecha_laboral, self.fecha_laboral)
        self.assertAlmostEqual(reporte["disponibles"], 5.0)
        self.assertAlmostEqual(reporte["reservadas"], 0.5)
        self.assertAlmostEqual(reporte["ocupacion"], 10.0)
        self.assertEqual(len(reporte["filas"]), 1)

    def test_hu07_resultado_de_referencia_del_tb1(self):
        # Ejemplo de P07 (TB1): 30 citas de Luis, 20 de Carmen (la mitad Atendidas) y 1 cancelada,
        # movidas a la semana del próximo lunes porque el paquete no reserva en fechas pasadas.
        demo, lunes, domingo = crear_clinica_tb1()
        reporte = demo.ocupacion_de_agenda(lunes, domingo)
        filas = reporte["filas"]
        self.assertAlmostEqual(filas[0]["disponibles"], 25.0)
        self.assertAlmostEqual(filas[0]["reservadas"], 15.0)
        self.assertAlmostEqual(filas[0]["ocupacion"], 60.0)
        self.assertAlmostEqual(filas[1]["disponibles"], 12.0)
        self.assertAlmostEqual(filas[1]["reservadas"], 10.0)
        self.assertAlmostEqual(filas[1]["ocupacion"], 100 * 10 / 12)
        self.assertAlmostEqual(reporte["disponibles"], 37.0)
        self.assertAlmostEqual(reporte["reservadas"], 25.0)
        self.assertAlmostEqual(reporte["ocupacion"], 100 * 25 / 37)

    def test_no_permite_fecha_pasada(self):
        ayer = date.today() - timedelta(days=1)
        with self.assertRaisesRegex(ValueError, "fecha ya pasó"):
            self.s.reservar_cita(self.paciente, self.medico, self.a_las(ayer, 9))


if __name__ == "__main__":
    unittest.main()
