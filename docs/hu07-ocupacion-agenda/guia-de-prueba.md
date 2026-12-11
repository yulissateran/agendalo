# Guía de prueba: ocupación de agenda por médico

## Cómo abrir el programa

En la terminal, dentro de la carpeta `agendalo`, escribe:

```
PYTHONPATH=src python3 -m agendalo
```

En Windows (PowerShell): `$env:PYTHONPATH="src"; python -m agendalo`.

- El programa ya tiene médicos y citas de ejemplo, aunque no los muestra al abrir:
  - **Luis Fernández Soto:** L a V, 08:00 a 13:00, con dos citas Reservadas el próximo martes.
  - **Ana Ríos Paredes:** M J S, 14:00 a 18:30, con una cita Reservada y una Cancelada el próximo martes.
  - **Carmen Ruiz Paz:** L a V, 14:00 a 19:00, sin citas.
- Para llegar a "Ocupación de agenda":
  1. escribe `3` y Enter (Administrador);
  2. escribe `7` y Enter (Ocupación de agenda).
- Las fechas cambian según el día en que pruebes. En esta guía, `<lunes>` y `<domingo>` son el lunes y el domingo de la semana del próximo martes.

## Preguntas

Cada pregunta empieza en "Ocupación de agenda", salvo la 5 y la 6.

### 1. ¿Calcula la ocupación de una semana?

- En Fecha de inicio escribe `<lunes>`; en Fecha de fin, `<domingo>`.
- Deberías ver:

```
Medico                           Disponibles   Reservadas    Ocupacion
----------------------------------------------------------------------
Luis Fernández Soto                  25.0 h       1.0 h        4.0 %
Ana Ríos Paredes                     13.5 h       0.5 h        3.7 %
Carmen Ruiz Paz                      25.0 h       0.0 h        0.0 %
----------------------------------------------------------------------
TOTAL CLINICA                        63.5 h       1.5 h        2.4 %
```

- La cita cancelada de Ana Ríos no cuenta: por eso tiene 0.5 h y no 1.0 h.

### 2. ¿Rechaza una fecha mal escrita?

- En Fecha de inicio escribe `2026-12-14`.
- Deberías ver:
  - `>> Error: la fecha debe tener el formato DD/MM/AAAA.`
  - otra vez `Fecha de inicio (DD/MM/AAAA):`

### 3. ¿Rechaza un rango invertido?

- En Fecha de inicio escribe `<domingo>`; en Fecha de fin, `<lunes>`.
- Deberías ver:
  - `>> Error: la fecha de inicio debe ser menor o igual que la fecha de fin.`
  - otra vez `Fecha de inicio (DD/MM/AAAA):`

### 4. ¿Avisa si no hay agenda en el periodo?

- En las dos fechas escribe `<domingo>`. Ningún médico atiende los domingos.
- Deberías ver `Sin agenda` en cada médico y en el total, y un aviso por médico:

```
Aviso: Luis Fernández Soto no tiene horas disponibles en el periodo seleccionado.
```

### 5. ¿Solo el Administrador ve "Ocupación de agenda"?

- En la pantalla de inicio escribe `1` (Admisión): no aparece la opción 7.
- Escribe `0` y luego `2` (Médico): tampoco aparece.
- Escribe `0` y luego `3` (Administrador): aquí sí aparece `7. Ocupación de agenda`.

### 6. ¿Reproduce el ejemplo del TB1?

- Abre el programa con `--pruebas` al final del comando.
- Busca la sección `HU07 OCUPACIÓN DE AGENDA`. Deberías ver:

```
Luis Fernández Soto                  25.0 h      15.0 h       60.0 %
Carmen Ruiz Paz                      12.0 h      10.0 h       83.3 %
----------------------------------------------------------------------
TOTAL CLINICA                        37.0 h      25.0 h       67.6 %
```

- Y debajo, una línea `OK:` por cada número, incluida la de la cita cancelada.
