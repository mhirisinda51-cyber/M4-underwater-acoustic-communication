"""Rutas comunes del proyecto (funcionan en Windows, Linux y macOS)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "docs" / "figures"
RESULTS_DIR = ROOT / "docs" / "results"

FIG_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
