# Hipótesis y limitaciones del modelo

## Parámetros del modelo base

| Parámetro | Valor | Unidad | Comentario |
|---|---|---|---|
| Nivel de fuente SL | 190 | dB re 1 µPa @ 1 m | Supuesto, típico de módems acústicos |
| Nivel de ruido NL | 60 | dB re 1 µPa (en la banda) | Ruido total en B = 1 kHz, equivale a 30 dB re µPa²/Hz |
| Ancho de banda B | 1 | kHz | Supuesto ilustrativo |
| Expansión geométrica | 20·log10(d) | dB | Esférica ideal (k = 2), d en metros |
| Absorción | Thorp | dB/km | f en kHz |
| Velocidad del sonido | 1500 | m/s | Valor medio |

## Modelo de ruido dependiente de la frecuencia

`src/noise_model.py` implementa el modelo empírico de Stojanovic (2006), que suma
turbulencia, tráfico marítimo (s = 0,5), oleaje/viento (w) y ruido térmico.
Se usa para obtener la banda de frecuencias óptima (`src/optimal_frequency.py`)
y para la validación con módems comerciales (`src/validation.py`).

## Limitaciones

- El modelo base usa un ruido constante; con él, la frecuencia más baja siempre
  parece la mejor. Por eso la banda óptima se calcula con el ruido de Stojanovic.
- SL y NL son supuestos, no mediciones ni datos de un módem concreto.
- Propagación esférica ideal: no incluye multitrayecto, refracción, efecto Doppler
  ni la variación de la velocidad del sonido con la profundidad.
- La capacidad de Shannon es una cota superior teórica, no una tasa alcanzable.
- No hay validación experimental: solo un contraste con datos publicados.
