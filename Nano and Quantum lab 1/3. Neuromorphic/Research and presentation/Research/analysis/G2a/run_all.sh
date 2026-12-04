#!/bin/zsh
# Runs the whole G2a re-analysis from a clean shell (any working directory).
# Reads the raw data (read only) and writes figures/G2a/*.pdf|png and analysis/G2a/results/*.json.
PY=/Users/killercookie/neuro_venv/bin/python
D="${0:A:h}"
for s in g2a_01_arrhenius.py g2a_02_thermometer.py g2a_03_lrs_vset.py g2a_04_recheck.py g2a_05_checks.py; do
  echo "=== $s"; "$PY" "$D/$s" || { echo "FAILED: $s"; exit 1; }
done
echo "ALL G2a SCRIPTS OK"
