"""X2 extra checks: zero-level drift of the pulsed SMD shot and t50 edge definition (read-only data)."""
import numpy as np, glob, os
from x2_budgets import read_pulse, Rof, smooth, DATA
P, t, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement/task4_opposite_pad_proper_setup.txt"))
pre = t < -0.15; post = t > t.max() - 2.0
print("t range", t.min(), t.max())
m = (t >= 0.25) & (t <= 2.05)
for lab, z in (("pre", pre), ("post", post)):
    z2, z1 = c2[z].mean(), c1[z].mean()
    print(f"{lab}: n {z.sum()}, CH2 zero {z2*1e3:.3f} mV, CH1 zero {z1*1e3:.4f} mV -> R = {Rof(c2[m].mean()-z2, c1[m].mean()-z1, 0.98):.0f}")
# last 1 us only
for a in (2.6, 3.0, 3.5):
    z = t > a
    print(f"post from {a}: n {z.sum()} CH1 {c1[z].mean()*1e3:.4f} CH2 {c2[z].mean()*1e3:.3f} R = {Rof(c2[m].mean()-c2[z].mean(), c1[m].mean()-c1[z].mean(), 0.98):.0f}")
