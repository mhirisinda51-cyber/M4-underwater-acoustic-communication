# Bitácora de uso de IA

Registro de los prompts relevantes, los errores detectados en las respuestas y cómo
se corrigieron. (Completar con las sesiones propias del proyecto.)

| Fecha | Herramienta | Prompt / objetivo | Error o problema detectado | Cómo se verificó / corrigió |
|---|---|---|---|---|
| AAAA-MM-DD | … | … | … | … |
| 2026-12-02 | Claude | Revisión de la memoria y del repositorio | La memoria daba como «SNR umbral» valores que eran Eb/N0 (QPSK y 16-QAM) | Se comparó con `modulation_model.py`, que ya convertía bien; se corrigió la tabla y se añadió un test |
| 2026-12-02 | Claude | Modelo de ruido y banda óptima | Con ruido constante el modelo no puede dar una banda óptima | Se implementó el modelo de Stojanovic (2006) y se comprobó el orden de magnitud con el artículo |
| 2026-12-02 | Claude | Validación con módems | Comparación solo cualitativa | Cálculo de la cota de Shannon a los alcances publicados y test que comprueba que ninguna tasa publicada la supera |
