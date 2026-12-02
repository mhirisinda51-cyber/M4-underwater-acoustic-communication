# Bitácora de uso de IA

Registro de los prompts relevantes, los errores detectados en las respuestas y cómo
se corrigieron. Ninguna cifra, fórmula o referencia propuesta por la IA se aceptó
sin contrastarla con el código, los tests o una fuente publicada.

| Fecha | Herramienta | Prompt / objetivo | Error o problema detectado | Cómo se verificó / corrigió |
|---|---|---|---|---|
| 2026-11-24 | ChatGPT | Implementar la fórmula de Thorp y la pérdida de propagación en Python | Riesgo de mezclar unidades: la expansión geométrica usa d en metros y la absorción usa d en km | Se comprobó a mano que TL(1 km) = 60 dB + α(f) y TL(10 km) = 80 dB + 10·α(f); ahora cubierto por tests |
| 2026-11-24 | ChatGPT | Script de comparación de modulaciones y su gráfica | La gráfica incluía 8-PSK, pero el modelo y la memoria solo usan BPSK, QPSK y 16-QAM | Se compararon los parámetros de `modulation_comparison.py` y `modulation_model.py` y se detectó la discrepancia |
| 2026-11-24 | ChatGPT | Redacción de la memoria en LaTeX | El texto generado usaba negrita de Markdown (`**...**`), que aparecía tal cual en el PDF | Revisión del PDF compilado; sustituido por `\textbf{}` |
| 2026-12-02 | Claude | Revisión de la memoria y del repositorio | La memoria daba como «SNR umbral» valores que eran Eb/N0 (QPSK y 16-QAM) | Se comparó con `modulation_model.py`, que ya convertía bien; se corrigió la tabla y se añadió un test |
| 2026-12-02 | Claude | Modelo de ruido y banda óptima | Con ruido constante el modelo no puede dar una banda óptima | Se implementó el modelo de Stojanovic (2006) y se comprobó el orden de magnitud con el artículo |
| 2026-12-02 | Claude | Validación con módems | Comparación solo cualitativa | Cálculo de la cota de Shannon a los alcances publicados y test que comprueba que ninguna tasa publicada la supera |
| 2026-12-02 | ChatGPT | Redactar filas para esta bitácora | Atribuía a ChatGPT trabajo hecho con Claude y confundía «banda de frecuencias óptima» con «ancho de banda óptimo» | Se comparó con el historial de commits y con `optimal_frequency.py`; se descartaron esas filas |
