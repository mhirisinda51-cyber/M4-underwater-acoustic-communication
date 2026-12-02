"""
Casos de prueba con resultado conocido (verificación del modelo).
Ejecutar desde la raíz del repositorio:  python -m pytest -v
"""
import math

import pytest

from capacity_model import shannon_capacity
from modulation_model import required_snr_db
from noise_model import noise_level_in_band_db, noise_psd_db
from optimal_frequency import optimal_frequency_khz
from propagation_delay import propagation_delay
from propagation_loss import transmission_loss
from thorp_model import thorp_absorption
from validation import evaluate, load_modems


# --- Thorp: valores calculados a mano con la fórmula (f en kHz, dB/km) ---
@pytest.mark.parametrize("f, expected", [(5, 0.382), (10, 1.187), (20, 4.134),
                                         (30, 8.280), (50, 17.467)])
def test_thorp_known_values(f, expected):
    assert thorp_absorption(f) == pytest.approx(expected, abs=1e-3)


def test_thorp_increases_with_frequency():
    values = [thorp_absorption(f) for f in range(1, 101)]
    assert all(b > a for a, b in zip(values, values[1:]))


# --- Pérdida de propagación: unidades (d en m para la expansión, km para α) ---
def test_spreading_loss_1km_is_60db_plus_absorption():
    assert transmission_loss(1, 5) == pytest.approx(60 + thorp_absorption(5))


def test_spreading_loss_10km_is_80db_plus_absorption():
    assert transmission_loss(10, 5) == pytest.approx(80 + 10 * thorp_absorption(5))


def test_transmission_loss_rejects_zero_distance():
    with pytest.raises(ValueError):
        transmission_loss(0, 10)


# --- Shannon ---
def test_shannon_snr_0db_gives_bandwidth():
    assert shannon_capacity(0, 1000) == pytest.approx(1000)


def test_shannon_snr_30db():
    assert shannon_capacity(30, 1000) == pytest.approx(1000 * math.log2(1001))


# --- Modulaciones: SNR requerida = Eb/N0 + 10·log10(bits/símbolo) ---
@pytest.mark.parametrize("mod, expected", [("BPSK", 9.6), ("QPSK", 12.61),
                                           ("16-QAM", 19.42)])
def test_required_snr(mod, expected):
    assert required_snr_db(mod) == pytest.approx(expected, abs=0.01)


# --- Latencia: 0,67 s por km ---
def test_delay_one_km():
    assert propagation_delay(1) == pytest.approx(2 / 3, abs=1e-3)


# --- Ruido de Stojanovic ---
def test_noise_decreases_between_1_and_30_khz():
    assert noise_psd_db(1) > noise_psd_db(10) > noise_psd_db(30)


def test_noise_in_band_adds_10logB():
    assert noise_level_in_band_db(10, 1000) == pytest.approx(noise_psd_db(10) + 30)


# --- Frecuencia óptima: disminuye con la distancia ---
def test_optimal_frequency_decreases_with_distance():
    f1, f10, f20 = (optimal_frequency_khz(d) for d in (1, 10, 20))
    assert f1 > f10 > f20


def test_optimal_frequency_order_of_magnitude():
    # Stojanovic (2006): del orden de 10-20 kHz a 1 km y pocos kHz a 10 km
    assert 10 < optimal_frequency_khz(1) < 30
    assert 3 < optimal_frequency_khz(10) < 10


# --- Validación: ninguna tasa publicada puede superar la cota de Shannon ---
def test_published_rates_below_shannon_bound():
    for modem in load_modems():
        assert evaluate(modem)["coherent"]
