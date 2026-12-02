# Resumen de resultados

Todas las cifras se regeneran con `python src/run_all.py`.

## 1. Absorción y pérdida de transmisión

| f (kHz) | α (dB/km) | TL 1 km (dB) | TL 10 km (dB) |
|---:|---:|---:|---:|
| 5 | 0,382 | 60,38 | 83,82 |
| 10 | 1,187 | 61,19 | 91,87 |
| 20 | 4,134 | 64,13 | 121,34 |
| 30 | 8,280 | 68,28 | 162,80 |
| 50 | 17,467 | 77,47 | 254,67 |

![Pérdida](figures/propagation_loss.png)

## 2. SNR y capacidad (modelo base: SL = 190 dB, NL = 60 dB en B = 1 kHz)

A 10 km: SNR = 46,18 dB (5 kHz), 38,13 dB (10 kHz), 8,66 dB (20 kHz), −32,80 dB (30 kHz).
Capacidad de Shannon: 15,34 kbit/s, 12,67 kbit/s, 3,06 kbit/s y ≈ 0.

![SNR](figures/snr_vs_distance.png)
![Capacidad](figures/capacity_vs_distance.png)

## 3. Banda de frecuencias óptima (ruido de Stojanovic)

| Distancia | 0,5 km | 1 km | 2 km | 5 km | 10 km | 20 km |
|---|---:|---:|---:|---:|---:|---:|
| f óptima (kHz) | 27,0 | 20,2 | 14,1 | 8,6 | 5,9 | 4,0 |

![Frecuencia óptima](figures/snr_relativa_frecuencia.png)

## 4. Modulaciones (BER 10⁻⁵, AWGN, 1000 símbolos/s)

| Modulación | Eb/N0 requerida | SNR requerida | Tasa ideal |
|---|---:|---:|---:|
| BPSK | 9,6 dB | 9,6 dB | 1000 bit/s |
| QPSK | 9,6 dB | 12,6 dB | 2000 bit/s |
| 16-QAM | 13,4 dB | 19,4 dB | 4000 bit/s |

SNR requerida = Eb/N0 + 10·log10(bits/símbolo).

## 5. Latencia (solo ida, c = 1500 m/s)

0,67 s a 1 km; 3,33 s a 5 km; 6,67 s a 10 km.

## 6. Validación

Ver `modem_validation.md`.
