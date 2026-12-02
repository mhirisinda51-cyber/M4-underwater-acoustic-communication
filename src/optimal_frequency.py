"""
Banda de frecuencias óptima en función de la distancia.

La SNR por unidad de frecuencia es SL − TL(d, f) − N(f). La frecuencia
óptima f0(d) minimiza TL(d, f) + N(f). El término de expansión geométrica
no depende de f, así que el óptimo solo depende de α(f)·d + N(f)
(Stojanovic, 2006).
"""
import numpy as np
import matplotlib.pyplot as plt

from config import FIG_DIR, RESULTS_DIR
from noise_model import noise_psd_db
from thorp_model import thorp_absorption

FREQS_KHZ = np.logspace(-1, 2, 20000)  # 0,1-100 kHz


def optimal_frequency_khz(distance_km, shipping=0.5, wind_m_s=0.0):
    """Frecuencia (kHz) que minimiza α(f)·d + N(f)."""
    cost = thorp_absorption(FREQS_KHZ) * distance_km + noise_psd_db(
        FREQS_KHZ, shipping, wind_m_s)
    return float(FREQS_KHZ[np.argmin(cost)])


def main():
    distances = [0.5, 1, 2, 5, 10, 20]
    rows = ["distance_km,f_opt_khz_w0,f_opt_khz_w10"]
    print("Frecuencia óptima (s = 0,5)")
    print("Distancia (km) | f0 viento 0 m/s | f0 viento 10 m/s")
    for d in distances:
        f0 = optimal_frequency_khz(d)
        f10 = optimal_frequency_khz(d, wind_m_s=10)
        print(f"{d:14} | {f0:15.1f} | {f10:16.1f}")
        rows.append(f"{d},{f0:.2f},{f10:.2f}")
    (RESULTS_DIR / "optimal_frequency.csv").write_text("\n".join(rows) + "\n",
                                                        encoding="utf-8")

    # Figura 1: AN(f) normalizado para varias distancias
    plt.figure(figsize=(8, 5))
    for d in [1, 5, 10, 50]:
        cost = thorp_absorption(FREQS_KHZ) * d + noise_psd_db(FREQS_KHZ)
        plt.plot(FREQS_KHZ, -(cost - cost.min()), label=f"{d} km")
    plt.xscale("log")
    plt.ylim(-30, 2)
    plt.xlabel("Frecuencia (kHz)")
    plt.ylabel("SNR relativa (dB)")
    plt.title("SNR relativa en función de la frecuencia (ruido de Stojanovic)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "snr_relativa_frecuencia.png", dpi=300)
    plt.close()

    # Figura 2: f0 frente a distancia
    d_axis = np.logspace(-0.5, 2, 60)
    plt.figure(figsize=(8, 5))
    plt.plot(d_axis, [optimal_frequency_khz(d) for d in d_axis])
    plt.xscale("log")
    plt.xlabel("Distancia (km)")
    plt.ylabel("Frecuencia óptima (kHz)")
    plt.title("Frecuencia óptima frente a distancia")
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "frecuencia_optima.png", dpi=300)
    plt.close()


if __name__ == "__main__":
    main()
