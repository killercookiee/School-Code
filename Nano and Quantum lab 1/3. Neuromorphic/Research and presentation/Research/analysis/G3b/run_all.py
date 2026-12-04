"""Run every G3b simulation in order (the programs live in Research/simulations/G3b/).

Usage: python run_all.py   (from any folder). Figures go to Research/figures/G3b/,
numbers to Research/simulations/G3b/results/*.json. Total CPU time about 2 minutes.
"""
import subprocess
import sys
from pathlib import Path

SIM = Path(__file__).resolve().parents[2] / "simulations" / "G3b"
for name in ["l1_waveforms.py", "l1_coupling_type.py", "l1_mismatch.py",
             "l2_coloring.py", "l2_maxcut.py", "l2_memory.py"]:
    print("==>", name, flush=True)
    subprocess.run([sys.executable, str(SIM / name)], check=True, cwd=str(SIM))
