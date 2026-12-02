"""
Modelo empírico de ruido ambiente submarino (Stojanovic, 2006).

Devuelve la densidad espectral de potencia del ruido en dB re 1 µPa²/Hz,
con f en kHz. Suma cuatro fuentes: turbulencia, tráfico marítimo,
oleaje/viento y ruido térmico.

Referencia: M. Stojanovic, "On the relationship between capacity and distance
in an underwater acoustic communication channel", WUWNet '06.
https://doi.org/10.1145/1161039.1161049
"""
import numpy as np


def noise_components_db(frequency_khz, shipping=0.5, wind_m_s=0.0):
    """Devuelve las cuatro componentes del ruido (dB re µPa²/Hz)."""
    f = np.asarray(frequency_khz, dtype=float)
    if np.any(f <= 0):
        raise ValueError("La frecuencia debe ser mayor que cero.")
    if not 0 <= shipping <= 1:
        raise ValueError("El factor de tráfico marítimo debe estar entre 0 y 1.")

    turbulence = 17 - 30 * np.log10(f)
    ships = (40 + 20 * (shipping - 0.5) + 26 * np.log10(f)
             - 60 * np.log10(f + 0.03))
    wind = (50 + 7.5 * np.sqrt(wind_m_s) + 20 * np.log10(f)
            - 40 * np.log10(f + 0.4))
    thermal = -15 + 20 * np.log10(f)
    return turbulence, ships, wind, thermal


def noise_psd_db(frequency_khz, shipping=0.5, wind_m_s=0.0):
    """Densidad espectral total del ruido (suma en potencia), dB re µPa²/Hz."""
    components = noise_components_db(frequency_khz, shipping, wind_m_s)
    total_linear = sum(10 ** (c / 10) for c in components)
    return 10 * np.log10(total_linear)


def noise_level_in_band_db(frequency_khz, bandwidth_hz, shipping=0.5, wind_m_s=0.0):
    """Nivel de ruido en la banda: NL = N(f) + 10·log10(B)."""
    return noise_psd_db(frequency_khz, shipping, wind_m_s) + 10 * np.log10(bandwidth_hz)


if __name__ == "__main__":
    print("Densidad espectral del ruido (Stojanovic), s = 0,5, w = 0 m/s")
    print("f (kHz) | N(f) (dB re µPa²/Hz)")
    for f in [1, 5, 10, 20, 30, 50]:
        print(f"{f:7} | {float(noise_psd_db(f)):.1f}")
