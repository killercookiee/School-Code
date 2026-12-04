#!/bin/zsh
# Run every working analysis script once, in dependency order, from any folder:
#     zsh /Users/killercookie/neuro_ws/Research/analysis/run_all.sh          (about 4 min)
# The raw data in /Users/killercookie/neuro_lab/neuromorph_phi/ are only read, never written.
# One status line per script (OK / FAIL, exit code, seconds). A failing script is reported and the next one runs.
# The full output of each script goes to analysis/run_logs/<script>.log.
# Not included: G3b/run_all.py (it re-runs the G3b simulations; use simulations/run_all.sh instead).
PY=/Users/killercookie/neuro_venv/bin/python
D="${0:A:h}"
LOGS="$D/run_logs"
mkdir -p "$LOGS"

progs=(
  # DC data (Tasks 2 and 3): G2a first, the others read its results/*.json
  G2a/g2a_01_arrhenius.py G2a/g2a_02_thermometer.py G2a/g2a_03_lrs_vset.py G2a/g2a_04_recheck.py G2a/g2a_05_checks.py
  B8/b8_rth_reconcile.py W2/w2_filament.py
  W3/w3_rt_loop.py B1_arrhenius.py B3/b3_thermal_test.py G1/G1_rt_definitions.py
  E2/E2_osc_tempco.py E3_firing_probability.py
  # pulsed data (Task 4): G2b in order 01 -> 04, then G1 (its json feeds B4), then B4
  G2b/g2b_01_resistance.py G2b/g2b_02_set_thermal.py G2b/g2b_03_relaxation.py G2b/g2b_04_r5c5_outcome.py
  G1/G1_pulse_voltage.py B4/b4_delay_law.py G1/G1_transmission.py
  # uncertainty budgets of all lab results
  X2/x2_budgets.py X2/x2_extra.py
  # plots of literature values (no lab data)
  C3/C3_energy_map.py D1_adc_bits.py F1/timescales.py H2/timeline.py
)

typeset -F SECONDS
nok=0; nfail=0; failed=()
for p in $progs; do
  log="$LOGS/${p//\//__}.log"
  t0=$SECONDS
  "$PY" -u "$D/$p" > "$log" 2>&1
  rc=$?
  dt=$(( SECONDS - t0 ))
  if (( rc == 0 )); then
    printf "OK    %-34s rc=0  %6.1f s\n" "$p" "$dt"; (( nok++ ))
  else
    printf "FAIL  %-34s rc=%-2d %6.1f s   (see %s)\n" "$p" "$rc" "$dt" "$log"; (( nfail++ )); failed+=("$p")
  fi
done
echo "done: $nok OK, $nfail failed${failed:+ ($failed)}"
