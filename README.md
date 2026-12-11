# Agéndalo
Elaboración de la Introducción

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
