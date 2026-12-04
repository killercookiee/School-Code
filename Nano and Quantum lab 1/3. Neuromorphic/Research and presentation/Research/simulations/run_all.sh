#!/bin/zsh
# Run every working sample program once, in a sensible order, from any folder:
#     zsh /Users/killercookie/neuro_ws/Research/simulations/run_all.sh            (about 7 min on a quiet machine)
# One status line per program (OK / FAIL, exit code, seconds). A failing program is reported and the next one
# runs. The full output of each program goes to simulations/run_logs/<program>.log.
# The programs rewrite their figures in Research/figures/<ID>/ (and W1 copies its trace to Presentation/assets/).
PY=/Users/killercookie/neuro_venv/bin/python
D="${0:A:h}"
LOGS="$D/run_logs"
mkdir -p "$LOGS"

progs=(
  # 1. one device as an oscillator
  G3a/run_dc.py G3a/run_osc.py G3a/run_map.py
  C1_oscillator.py C1_consolidated.py C2_pa_neuron.py E1/E1_oscillator_estimate.py
  # 2. coupled oscillators (l1_waveforms must run before l2_maxcut, which reads its coupling constant)
  G3b/l1_waveforms.py G3b/l1_coupling_type.py G3b/l1_mismatch.py
  G3b/l2_coloring.py G3b/l2_maxcut.py G3b/l2_memory.py
  C4_coupled_oscillators.py C5_oim_phase_model.py
  # 3. spiking neurons and a small classifier
  G3c/g3c_1_lif.py G3c/g3c_2_stochastic.py G3c/g3c_3_coincidence.py G3c/g3c_4_two_device.py G3c/g3c_5_classifier.py
  # 4. Task-5 bench prediction (the plot reads the trace file written by the first script)
  W1/w1_task5_trace.py W1/w1_plot_trace.py
  # 5. others
  A2_thermal_memristor_sim.py A3_plots.py B4/B4_lumped_delay.py E4_vo2_delay_reservoir.py C5_maher_temperature.py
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
    printf "OK    %-38s rc=0  %6.1f s\n" "$p" "$dt"; (( nok++ ))
  else
    printf "FAIL  %-38s rc=%-2d %6.1f s   (see %s)\n" "$p" "$rc" "$dt" "$log"; (( nfail++ )); failed+=("$p")
  fi
done
echo "done: $nok OK, $nfail failed${failed:+ ($failed)}"
