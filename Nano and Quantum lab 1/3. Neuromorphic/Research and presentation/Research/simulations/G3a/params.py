"""Calibrated device for the oscillator predictions (variant B2 of run_dc.py).  Values are copied here so the
oscillator scripts run without re-running the calibration; run_dc.py prints and stores the same numbers."""
import vo2model as vm

RTH_HRS = 83e3       # K/W, reproduces V_set = 2.79 V in the simulated DC sweep (range 78-91 K/mW for +-0.09 V)
RTH_LRS = 184e3      # K/W, from P_reset = 0.194 mW = (T_off - T0)/Rth_on
VH, RON = 0.27, 20.0 # LRS: constant-voltage element (measured 0.23-0.30 V) with a small positive series R
CP = 100e-12         # parasitic cable capacitance (assumed)
TAU_FAST, TAU_SLOW = 0.1e-6, 10e-6   # thermal time constants: "2p2-like" and "slow" case


def device(tau=TAU_FAST, **kw):
    rt = vm.fit_rt()
    scale = 52e3 / vm.R_ins(rt, vm.T0_ROOM)
    p = dict(mode="filament", Rth=RTH_HRS, Rth_on=RTH_LRS, tau_th=tau, scale=scale, Vh=VH, Ron=RON)
    p.update(kw)
    return vm.Device(rt, **p)
