"""Build every data figure, the photos and the contact sheet; check the numbers against the lab report.

    /Users/killercookie/neuro_venv/bin/python make_all.py [name ...]
"""
import sys

import data
import figs
import photos
import contact
from style import update_assets

ALL = {
    "iv_loop_r5c5": figs.fig_iv_loop,
    "iv_five_devices": figs.fig_five_devices,
    "vset_vreset_loops": figs.fig_vset_vreset,
    "rt_r5c5": figs.fig_rt,
    "rt_arrhenius": figs.fig_arrhenius,
    "pulse_probe_test": figs.fig_probe,
    "pulse_smd_resistance": figs.fig_smd,
    "pulse_r5c5_no_switch": figs.fig_r5c5_pulse,
    "relax_2p2_set": figs.fig_sup_set,
    "relax_2p2_recovery": figs.fig_sup_relax,
    "loadline_design": figs.fig_loadline,
    "photos": photos.make_all,
}

if __name__ == "__main__":
    data.check_against_report()
    names = sys.argv[1:] or list(ALL)
    for n in names:
        if n == "contact":
            continue
        print(n)
        ALL[n]()
    update_assets(figs.ENTRIES + photos.ENTRIES)
    if not sys.argv[1:] or "contact" in names:
        contact.make()
