# Agéndalo

Sistema de gestión de citas para la Clínica Divino Niño Jesús (San Juan de Miraflores, Lima).

## Orden de exposición

1. Víctor: caso y problema principal (breve).
2. Yulissa: demo y código de HU02 Registrar médico, HU01 Registrar paciente y HU06 Historial del paciente.
3. Jeremías: demo y código de HU03 Reservar cita, HU04 Reprogramar cita y HU05 Cancelar cita; diagrama de clases UML.
4. Víctor: demo y código de HU07 Ocupación de agenda; mejoras para la siguiente versión.

## Problemática

La clínica agenda sus citas a mano, en cuadernos físicos y por WhatsApp.
El problema central es el cruce de horarios: dos recepcionistas pueden agendar el mismo turno sin saberlo.
De ahí vienen las demoras en Admisión, los turnos vacíos por cancelaciones que pasan desapercibidas y los historiales en papel que se pierden o deterioran.

## Nuestra solución

Agéndalo centraliza pacientes, médicos y citas en un solo programa de consola en Python.
Antes de reservar, verifica que el médico atienda ese día y horario y que ni el médico ni el paciente tengan otra cita a la misma hora, así no hay cruces.

Diagrama de clases: [docs/diagrama-de-clases.png](docs/diagrama-de-clases.png)

1. HU01 Registrar paciente.
2. HU02 Registrar médico.
3. HU03 Reservar cita.
4. HU04 Reprogramar cita.
5. HU05 Cancelar cita.
6. HU06 Consultar historial del paciente.
7. HU07 Calcular ocupación de agenda por médico.

## Diagrama de clases UML

![Diagrama de clases UML de Agéndalo](docs/diagrama-de-clases.png)

## Conclusiones

- Se reemplazó el registro manual por un sistema que centraliza pacientes, médicos y citas.
- Las validaciones de la reserva evitan cruces de horario, y los estados Reservada, Atendida y Cancelada permiten seguir cada cita.
- La ocupación de agenda apoya las decisiones: con los datos de ejemplo, la clínica llega a 67.6 % (Carmen 83.3 %, Luis 60 %).
- Es un prototipo de consola: aún no tiene contraseñas, ni guarda los datos al cerrar, ni envía recordatorios.

## Recomendaciones

Mejoras para la siguiente versión:

- Registrar consulta (HU08): diagnóstico, receta y observaciones de cada atención.
- Inicio de sesión por rol, con usuario y contraseña, para proteger los datos de los pacientes (Ley N.° 29733).
- Guardar los datos (persistencia) en una base de datos, con respaldo, para no perderlos al cerrar.

Además: recordatorios de citas por WhatsApp o SMS, e implementar el sistema de forma progresiva en Admisión y Caja, capacitando al personal.

## Cómo ejecutar

Necesita Python 3.12 o posterior. Desde la carpeta `agendalo`:

- macOS o Linux:

  ```
  PYTHONPATH=src python3 -m agendalo
  ```

- Windows (PowerShell):

  ```
  $env:PYTHONPATH="src"; python -m agendalo
  ```

Para ver solo la prueba automática con los datos de ejemplo, agregue `--pruebas` al final del comando.

## Estado de esta versión

### Historias implementadas

| Historia | Rol | Opción | Guía |
|---|---|---|---|
| HU01 Registrar paciente | Admisión | 1 | `docs/hu01-registrar-paciente/` |
| HU02 Registrar médico | Administrador | 2 | `docs/hu02-registrar-medico/` |
| HU03 Reservar cita | Admisión | 3 | `docs/hu03-hu05-citas/` |
| HU04 Reprogramar cita | Admisión | 4 | `docs/hu03-hu05-citas/` |
| HU05 Cancelar cita | Admisión | 5 | `docs/hu03-hu05-citas/` |
| HU06 Consultar historial del paciente (búsqueda por DNI o nombre) | Médico | 6 | `docs/hu06-historial-paciente/` |
| HU07 Calcular ocupación de agenda por médico | Administrador | 7 | `docs/hu07-ocupacion-agenda/` |

### Pendientes

- **HU08 Registrar consulta (diagnóstico, receta y observaciones):** mejora futura. La clase `Cita` ya tiene `atender()` para pasar una cita a "Atendida", pero todavía no hay pantalla.
- Inicio de sesión con contraseña: hoy el rol se elige sin contraseña, así que la separación por rol es solo de navegación y no protege los datos.

### Datos de ejemplo

Al abrir, el programa carga estos datos ficticios, sin mostrarlos:

- **Médicos:** Luis Fernández Soto (CMP 054321), Ana Ríos Paredes (CMP 061234) y Carmen Ruiz Paz (CMP 072345).
- **Pacientes:** Ana María Quispe Rojas (DNI 45678912), Jorge Salas Medina (DNI 41234567), Rosa Lara Díaz (DNI 47777777, sin citas) y Pedro Quispe Lara (DNI 43333333, sin citas).
- **Citas:** cuatro citas del próximo martes (C0001 a C0004), una de ellas cancelada.
- **Ejemplo del TB1 para HU07:** solo en `--pruebas`, en una clínica aparte: Luis y Carmen Ruiz Paz con CMP 065432 (L M X, 14:00 a 18:00), con 51 citas en la semana del próximo lunes.

### Los datos se pierden al cerrar

Los datos viven en memoria, en las listas de `Clinica`: al cerrar el programa se pierde todo lo registrado y la siguiente vez vuelven a cargarse solo los datos de ejemplo. Guardar los datos en un archivo o una base de datos queda como mejora para la siguiente versión.

## Diseño de clases

- `Persona` (abstracta): nombres y apellidos; obliga a sus hijas a implementar `describir()` y `validar()`.
  - `Medico(Persona, Reportable)`: CMP, especialidad, días y horario; calcula `horas_por_dia()`, `horas_semanales()` y `horas_disponibles()` de un periodo.
  - `Paciente(Persona)`: DNI, teléfono y fecha de nacimiento; calcula `edad()`.
- `Reportable` (interfaz): solo define `generar_reporte()`; la implementan `Medico` y `Cita`.
- `Cita(Reportable)`: se asocia con un paciente y un médico; su estado solo cambia con sus métodos de transición; `ocupa_horario()` dice si bloquea el horario.
- `Clinica`: agrega médicos y pacientes, y compone las citas (solo `reservar_cita` las crea); calcula `ocupacion_de_agenda()` de un periodo.
- Todos los atributos son privados (`__`) y se leen con `@property`.
- Excepciones propias en `excepciones.py`: `AgendaloError`, `DatoInvalidoError` y `RegistroDuplicadoError`.

### Transiciones de estado de una cita

| Desde | Hacia | Método | Bloquea el horario |
|---|---|---|---|
| Reservada | Reservada (otra fecha) | `reprogramar()` | Sí |
| Reservada | Cancelada | `cancelar()` | No: el horario queda libre |
| Reservada | Atendida | `atender()` | Sí |
| Cancelada o Atendida | cualquiera | — | Se rechaza con `DatoInvalidoError` |

## Pruebas

`--pruebas` ejecuta cada historia con los datos de ejemplo. Cada caso termina con `verificar()`, que imprime `OK: ...` o lanza `AssertionError` y detiene la prueba si el resultado no es el esperado. La salida real está copiada al final de `src/agendalo/__main__.py`, en la ZONA DE PRUEBAS.

Pruebas automáticas: `python3 -m unittest` desde la raíz del repo (9 pruebas en `tests/test_agendalo.py`).
Son las pruebas de Víctor (`prueba_completa.py` de la entrega) adaptadas al paquete `agendalo`.
