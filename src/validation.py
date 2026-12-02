"""
Validación cuantitativa con módems acústicos comerciales.

Para cada módem de data/modems_comerciales.csv:
  - frecuencia central fc y ancho de banda B a partir de su banda publicada,
  - pérdida TL(d, fc) al alcance publicado,
  - ruido en la banda con el modelo de Stojanovic: NL = N(fc) + 10·log10(B),
  - cota de Shannon C = B·log2(1 + SNR) con un nivel de fuente SL supuesto,
  - nivel de fuente mínimo para que la cota de Shannon iguale la tasa publicada.

Criterio de coherencia: la tasa publicada debe quedar por DEBAJO de la cota
de Shannon (ningún módem real puede superarla), y el SL mínimo debe ser
físicamente razonable (por debajo de los ~185-195 dB re µPa @ 1 m habituales).
"""
import csv
import math

import matplotlib.pyplot as plt

from capacity_model import shannon_capacity
from config import DATA_DIR, FIG_DIR, RESULTS_DIR
from noise_model import noise_level_in_band_db
from propagation_loss import transmission_loss

SOURCE_LEVEL_DB = 190.0  # supuesto, dB re µPa @ 1 m


def load_modems(path=DATA_DIR / "modems_comerciales.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def evaluate(modem, source_level_db=SOURCE_LEVEL_DB):
    f_min, f_max = float(modem["f_min_khz"]), float(modem["f_max_khz"])
    fc = (f_min + f_max) / 2
    bandwidth_hz = (f_max - f_min) * 1000
    distance_km = float(modem["alcance_km"])
    published_bps = float(modem["tasa_max_bps"])

    tl = transmission_loss(distance_km, fc)
    nl = float(noise_level_in_band_db(fc, bandwidth_hz))
    snr = source_level_db - tl - nl
    bound = shannon_capacity(snr, bandwidth_hz)

    snr_needed = 10 * math.log10(2 ** (published_bps / bandwidth_hz) - 1)
    sl_min = snr_needed + tl + nl

    return {
        "modem": f'{modem["modem"]} {modem["banda"]}',
        "fc_khz": fc, "B_hz": bandwidth_hz, "d_km": distance_km,
        "TL_db": tl, "NL_db": nl, "SNR_db": snr,
        "shannon_bps": bound, "published_bps": published_bps,
        "efficiency": published_bps / bound, "SL_min_db": sl_min,
        "coherent": published_bps <= bound,
    }


def main():
    results = [evaluate(m) for m in load_modems()]
    header = list(results[0].keys())
    with open(RESULTS_DIR / "validation_results.csv", "w", newline="",
              encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        for r in results:
            writer.writerow({k: (f"{v:.2f}" if isinstance(v, float) else v)
                             for k, v in r.items()})

    print(f"Validación con módems comerciales (SL supuesto = {SOURCE_LEVEL_DB} dB)")
    print("Módem | fc | B | d | SNR | Cota Shannon | Publicada | Eficiencia | SL mín. | Coherente")
    for r in results:
        print(f'{r["modem"]} | {r["fc_khz"]:.1f} kHz | {r["B_hz"]/1000:.0f} kHz | '
              f'{r["d_km"]:.0f} km | {r["SNR_db"]:.1f} dB | '
              f'{r["shannon_bps"]/1000:.1f} kbit/s | {r["published_bps"]/1000:.2f} kbit/s | '
              f'{100*r["efficiency"]:.0f} % | {r["SL_min_db"]:.1f} dB | '
              f'{"sí" if r["coherent"] else "NO"}')

    labels = [r["modem"].replace("Teledyne Benthos ATM ", "Benthos ") for r in results]
    x = range(len(results))
    plt.figure(figsize=(8, 5))
    plt.bar([i - 0.2 for i in x], [r["shannon_bps"] / 1000 for r in results],
            width=0.4, label="Cota de Shannon (modelo)")
    plt.bar([i + 0.2 for i in x], [r["published_bps"] / 1000 for r in results],
            width=0.4, label="Tasa máxima publicada")
    plt.xticks(list(x), labels)
    plt.ylabel("Tasa de datos (kbit/s)")
    plt.title("Modelo frente a módems comerciales (alcance publicado)")
    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "validacion_modems.png", dpi=300)
    plt.close()


if __name__ == "__main__":
    main()
