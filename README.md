# Underwater Acoustic Communication for AUVs and ROVs

![ROV developed at USC](docs/images/rov-robot.jpeg)
## 1. Introducción

La comunicación es uno de los aspectos más importantes en el desarrollo de vehículos submarinos, tanto autónomos (AUV) como operados remotamente (ROV). Permite transmitir información entre el vehículo y la estación de superficie, como datos de sensores, información de navegación y órdenes de control.

Sin embargo, las comunicaciones bajo el agua presentan dificultades diferentes a las de los sistemas convencionales. Las ondas de radio tienen muchas limitaciones en este entorno, por lo que las ondas acústicas se utilizan habitualmente para transmitir información a través del agua.

El objetivo de este proyecto es estudiar el comportamiento de las comunicaciones acústicas submarinas mediante un modelo desarrollado en Python. Se analizarán factores como la distancia, la frecuencia, la atenuación, el ruido y la capacidad de transmisión, con el fin de comprender qué prestaciones se pueden conseguir en diferentes condiciones.

## 2. Motivación y experiencia previa

Este trabajo también está relacionado con mi experiencia anterior en el desarrollo de un vehículo submarino operado remotamente (ROV) durante mi estancia en la USC.

En aquel proyecto trabajé en el desarrollo de una plataforma submarina que integraba diferentes sistemas electrónicos y de control, entre ellos Raspberry Pi 4, Pixhawk 6C y ArduSub.

La arquitectura de comunicación utilizaba una conexión Ethernet mediante un cable tether entre el vehículo y la estación de superficie. También se utilizaron MAVLink para el intercambio de datos de control y telemetría, y WebRTC para la transmisión de vídeo.

Esta experiencia me permitió conocer algunos de los retos relacionados con la comunicación y el control de vehículos submarinos.

A partir de este trabajo surge el interés por estudiar otra alternativa de comunicación: la transmisión acústica bajo el agua. En este proyecto se analizará su comportamiento y se estudiarán sus posibilidades de aplicación en sistemas AUV y ROV.

## 3. Objetivos del proyecto

Los principales objetivos son:

- Estudiar la absorción acústica del agua mediante la fórmula de Thorp.
- Analizar las pérdidas de propagación en función de la distancia y la frecuencia.
- Modelar el ruido ambiente (modelo de Stojanovic) y calcular la relación señal-ruido (SNR).
- Deducir la banda de frecuencias óptima en función de la distancia.
- Estimar la capacidad teórica del canal utilizando la fórmula de Shannon.
- Comparar diferentes técnicas de modulación.
- Analizar la relación entre el alcance de comunicación y la tasa de datos.
- Calcular la latencia de propagación de las señales acústicas.
- Contrastar los resultados obtenidos con las especificaciones de módems acústicos comerciales.

## 4. Metodología

El modelo se ha desarrollado en Python mediante una serie de scripts que permiten estudiar la comunicación acústica submarina.

Primero, se ha calculado la absorción acústica mediante la fórmula de Thorp y se han estimado las pérdidas de propagación para distintas distancias y frecuencias. Después, se ha calculado la relación señal-ruido (SNR) y se ha estimado la capacidad teórica del canal mediante la fórmula de Shannon.

También se han comparado distintas modulaciones y se ha calculado la latencia de propagación. Finalmente, los resultados se han contrastado cualitativamente con especificaciones publicadas de módems acústicos comerciales.

## 5. Herramientas utilizadas

- Python
- NumPy
- Matplotlib
- Git y GitHub

## 6. Organización del repositorio

```
data/        modems_comerciales.csv (datos publicados para la validación)
src/         código del modelo (un módulo por etapa) y run_all.py
tests/       casos de prueba con resultado conocido (pytest)
notebooks/   analisis_modelo.ipynb (reproduce los resultados principales)
docs/        figuras, tablas de resultados, hipótesis, validación y bitácora de IA
previous_rov_project/  material del proyecto ROV anterior (contexto)
```

| Módulo | Qué calcula |
|---|---|
| `thorp_model.py` | Absorción de Thorp α(f) en dB/km |
| `propagation_loss.py` | Pérdida total TL = 20·log10(d) + α·d |
| `noise_snr.py` | SNR = SL − TL − NL (modelo base, ruido constante) |
| `noise_model.py` | Ruido ambiente dependiente de f (Stojanovic, 2006) |
| `optimal_frequency.py` | Banda de frecuencias óptima frente a la distancia |
| `capacity_model.py` | Capacidad de Shannon |
| `modulation_model.py` | BPSK, QPSK y 16-QAM con umbrales de SNR |
| `propagation_delay.py` | Latencia de propagación |
| `validation.py` | Contraste cuantitativo con módems comerciales |

## 7. Resultados principales

- La absorción pasa de 0,38 dB/km a 5 kHz a 17,5 dB/km a 50 kHz.
- A 10 km (modelo base, B = 1 kHz) la capacidad teórica es ≈ 15,3 kbit/s a 5 kHz y ≈ 0 a 30 kHz.
- Banda óptima (ruido de Stojanovic): ≈ 20 kHz a 1 km, ≈ 9 kHz a 5 km, ≈ 6 kHz a 10 km.
- Latencia: 0,67 s por kilómetro (solo ida).
- Validación: las tasas publicadas por Teledyne Benthos (15,36 kbit/s) quedan por debajo de la cota de Shannon del modelo (≈ 20 % de la cota).

Detalle en [docs/results_summary.md](docs/results_summary.md), [docs/modem_validation.md](docs/modem_validation.md) y [docs/model_assumptions.md](docs/model_assumptions.md).

![Capacidad](docs/figures/capacity_vs_distance.png)

## 8. Estado del proyecto

Modelo implementado, verificado con tests y contrastado con datos publicados.
La bitácora de uso de IA está en [docs/bitacora_ia.md](docs/bitacora_ia.md).

## 9. Referencias

- Zia, M. Y. I., Poncela, J. y Otero, P. (2021). *State-of-the-art underwater acoustic communication modems: Classifications, analyses and design challenges*. Wireless Personal Communications, 116(2), 1325–1360. https://doi.org/10.1007/s11277-020-07431-x
- Stojanovic, M. (2006). *On the relationship between capacity and distance in an underwater acoustic communication channel*. WUWNet '06. https://doi.org/10.1145/1161039.1161049
- Teledyne Benthos, *Acoustic Modem Selection Guide*. https://www.teledynemarine.com/brands/benthos/acoustic-modems
- UNAVLAB, *uWave Specification*. https://docs.unavlab.com/documentation/EN/uWAVE/uWAVE_Specification_en.html

## 10. Cómo reproducir los resultados

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt

python src/run_all.py      # regenera tablas, docs/figures/ y docs/results/
python -m pytest -v        # ejecuta los casos de prueba
```
