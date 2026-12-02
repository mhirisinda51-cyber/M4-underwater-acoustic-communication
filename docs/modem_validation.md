# Validación con módems acústicos comerciales

## Datos publicados

Los datos están en `data/modems_comerciales.csv`.

| Módem | Banda | Tasa máxima publicada | Alcance típico |
|---|---|---:|---:|
| Teledyne Benthos ATM | LF 9–14 kHz | 15 360 bit/s (PSK) | ≥ 6 km |
| Teledyne Benthos ATM | MF 16–21 kHz | 15 360 bit/s (PSK) | ≥ 4 km |
| Teledyne Benthos ATM | Band C 22–27 kHz | 15 360 bit/s (PSK) | ≥ 2 km |

Fuente: Teledyne Benthos, *Acoustic Modem Selection Guide*,
https://www.teledynemarine.com/brands/benthos/acoustic-modems

Otro dato de referencia: UNAVLAB uWave, hasta 634 bit/s y hasta 1000 m
(https://docs.unavlab.com/documentation/EN/uWAVE/uWAVE_Specification_en.html).
No se usa en el cálculo porque su especificación no indica la banda de frecuencias.

## Método (`src/validation.py`)

Para cada banda: frecuencia central fc, B = ancho de la banda publicada,
d = alcance publicado. Se calcula TL(d, fc), el ruido en la banda con el modelo de
Stojanovic (NL = N(fc) + 10·log10 B), la SNR con SL = 190 dB y la cota de Shannon.
También se calcula el nivel de fuente mínimo para que la cota iguale la tasa publicada.

**Criterio:** ningún módem real puede superar la cota de Shannon, así que la tasa
publicada debe quedar por debajo de la cota, con un SL mínimo físicamente razonable.

## Resultados (`docs/results/validation_results.csv`)

| Banda | SNR | Cota de Shannon | Publicada | Publicada / cota | SL mínimo |
|---|---:|---:|---:|---:|---:|
| LF (11,5 kHz, 6 km) | 40,1 dB | 66,6 kbit/s | 15,36 kbit/s | 23 % | 158,6 dB |
| MF (18,5 kHz, 4 km) | 42,1 dB | 70,0 kbit/s | 15,36 kbit/s | 22 % | 156,6 dB |
| Band C (24,5 kHz, 2 km) | 52,8 dB | 87,6 kbit/s | 15,36 kbit/s | 18 % | 145,9 dB |

![Validación](figures/validacion_modems.png)

## Conclusión

Las tres tasas publicadas quedan por debajo de la cota del modelo (coherente), y los
módems alcanzan aproximadamente un 20 % de la cota de Shannon, lo esperable en un
canal real con multitrayecto, Doppler, codificación y sincronización. El SL mínimo
necesario (146–159 dB) es muy inferior a los ~190 dB supuestos, por lo que el modelo
no contradice los datos publicados. No es una validación experimental.
