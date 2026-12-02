"""Ejecuta todo el modelo y regenera tablas y figuras en docs/figures y docs/results."""
import runpy
from pathlib import Path

SRC = Path(__file__).resolve().parent
SCRIPTS = [
    "thorp_model.py", "propagation_loss.py", "noise_snr.py", "capacity_model.py",
    "noise_model.py", "optimal_frequency.py", "modulation_model.py",
    "propagation_delay.py", "validation.py",
    "plot_thorp.py", "plot_propagation_loss.py", "plot_snr.py",
    "plot_capacity.py", "modulation_comparison.py",
]

if __name__ == "__main__":
    import matplotlib
    matplotlib.use("Agg")  # sin ventanas: solo guarda las figuras
    for script in SCRIPTS:
        print(f"\n===== {script} =====")
        runpy.run_path(str(SRC / script), run_name="__main__")
    print("\nFiguras en docs/figures/ y tablas en docs/results/")
