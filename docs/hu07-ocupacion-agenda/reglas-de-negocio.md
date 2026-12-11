# HU07 Calcular ocupación de agenda por médico: reglas de negocio

## Para qué sirve

- El administrador ve qué parte del horario de cada médico ya está tomada por citas en un periodo.
- Con ese dato decide si hace falta abrir más horario o si un médico tiene la agenda libre.

## Quién puede hacerlo

- **Administrador:** ve la opción "7. Ocupación de agenda".
- **Admisión y Médico:** tienen su propio menú, sin esa opción.

## Cómo se consulta

1. En la pantalla de inicio, la persona elige "3. Administrador".
2. Elige "7. Ocupación de agenda".
3. El programa pide la fecha de inicio y la fecha de fin del periodo.
4. Si una fecha está mal escrita o el rango está invertido:
   - el programa dice qué está mal;
   - pide las dos fechas otra vez.
5. Con un periodo válido, muestra una fila por médico y el total de la clínica:
   - horas disponibles;
   - horas reservadas;
   - porcentaje de ocupación.
6. Si un médico no atiende ningún día del periodo, muestra "Sin agenda" y un aviso.
7. Espera Enter para volver al menú.

### Ejemplo de lo que ve el administrador (ejemplo del TB1)

```
===== CLINICA DIVINO NINO JESUS =====
       OCUPACION DE AGENDA POR MEDICO
Periodo: 23/11/2026 al 29/11/2026

Medico                           Disponibles   Reservadas    Ocupacion
----------------------------------------------------------------------
Luis Fernández Soto                  25.0 h      15.0 h       60.0 %
Carmen Ruiz Paz                      12.0 h      10.0 h       83.3 %
----------------------------------------------------------------------
TOTAL CLINICA                        37.0 h      25.0 h       67.6 %
```

## Reglas

### Periodo

- **Regla:** las fechas tienen el formato DD/MM/AAAA.
  - Mensaje si no se cumple: `>> Error: la fecha debe tener el formato DD/MM/AAAA.`
- **Regla:** la fecha de inicio es menor o igual que la fecha de fin. Ambas fechas se incluyen.
  - Mensaje si no se cumple: `>> Error: la fecha de inicio debe ser menor o igual que la fecha de fin.`
- Se puede consultar un periodo pasado o futuro.

### Cálculos

- Cada cita dura 30 minutos, es decir, 0.5 h.
- **Horas disponibles** = horas de atención de cada día × días de atención del médico dentro del periodo.
  - Ejemplo: Luis atiende L a V de 08:00 a 13:00 → 5 h × 5 días = 25 h.
- **Horas reservadas** = citas del médico en el periodo que ocupan horario × 0.5 h.
  - Ocupan horario las citas "Reservada" y "Atendida".
  - Las citas "Cancelada" no cuentan: su horario quedó libre.
  - Ejemplo: 30 citas de Luis → 30 × 0.5 = 15 h.
- **Ocupación** = horas reservadas ÷ horas disponibles × 100, con un decimal.
  - Ejemplo: 15 ÷ 25 × 100 = 60.0 %.
- **Total de la clínica:** suma las horas disponibles y reservadas de todos los médicos, y calcula la ocupación con esas sumas.
  - Ejemplo: (15 + 10) ÷ (25 + 12) × 100 = 67.6 %. No es el promedio de 60.0 % y 83.3 %.
- Si no hay horas disponibles, no se divide entre cero: se muestra "Sin agenda".

## Dónde está cada cálculo

- `Medico.horas_por_dia()`, `Medico.dias_de_atencion_en_rango()` y `Medico.horas_disponibles()`.
- `Cita.ocupa_horario()`: dice si la cita es Reservada o Atendida. También la usan las reglas de horario ocupado de HU03 y HU04.
- `Clinica.horas_reservadas()` y `Clinica.ocupacion_de_agenda()`.

## Datos de ejemplo

- En el menú se usan los médicos y las citas de HU02 a HU06.
- La prueba automática (`--pruebas`) arma aparte el ejemplo del TB1:
  - **Luis Fernández Soto** (CMP 054321): L a V, 08:00 a 13:00, con 30 citas Reservadas.
  - **Carmen Ruiz Paz** (CMP 065432): L M X, 14:00 a 18:00, con 20 citas, la mitad Atendidas.
  - Una cita cancelada de Luis, que no suma horas.
- El TB1 usa la semana del 23/11/2026 al 29/11/2026, que ya pasó, y no se pueden reservar citas en fechas pasadas. Por eso la prueba usa la semana del próximo lunes, con las mismas citas por día. Los números son los mismos.

## Criterios de aceptación

- Pide un periodo válido y rechaza fechas mal escritas o un rango invertido.
- Muestra por médico las horas disponibles, las horas reservadas y la ocupación.
- Muestra el total de la clínica.
- No cuenta las citas canceladas.
- Muestra "Sin agenda" si un médico no tiene horas disponibles en el periodo.
- Solo el rol Administrador ve esta opción.
