# Task 4: read Nanoscope STS files (I-V), average, smooth, differentiate, plot.
# Usage: python3 sts.py <name> [--flip] <file1> <file2> ...
#   e.g. python3 sts.py mos2 ../okt_22/stm_10_11_a_mos2.00*
#        python3 sts.py hopg --flip ../okt_22/GR_10_A.00*
# --flip inverts the current sign (pair 10's controller records the opposite sign).
# Points at the ADC limit (saturated current) are discarded.
import re, sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

SMOOTH = 31   # Savitzky-Golay window (points) for dI/dU, polynomial order 2


def read_sts(path):
    """Return bias (V), forward current (nA), reverse current (nA); saturated points are NaN."""
    raw = open(path, 'rb').read()
    head = raw[:raw.find(b'\\*File list end')].decode('latin1')
    num = lambda key: float(re.findall(re.escape(key) + r' [^\n]*?(-?[\d.]+) m?V\s*$', head, re.M)[-1])
    off = int(re.findall(r'\\Data offset: (\d+)', head)[-1])
    n = int(re.findall(r'\\Samps/line: (\d+)', head)[-1])
    if '@4:Ramp Begin:' in head:                  # newer header (our set-up)
        begin, end = num('@4:Ramp Begin:'), num('@4:Ramp End:')
    else:                                         # older header (pair 10): offset +- size/2
        size, offset = num('@4:Ramp size:'), num('@4:Ramp offset:')
        begin, end = offset - size / 2, offset + size / 2
    zscale = num('@4:Z scale:')                   # V
    sens = float(re.findall(r'@Sens. Current: V ([\d.]+)', head)[0])   # nA/V
    counts = np.frombuffer(raw, '<i2', 2 * n, off).astype(float)
    counts[np.abs(counts) >= 32700] = np.nan      # saturated
    counts[[0, n]] = np.nan                       # first point of each sweep is a switching spike
    data = counts * zscale / 65536 * sens
    bias = np.linspace(begin, end, n) / 1000      # mV -> V
    return bias, data[:n], data[n:]


def main():
    args = sys.argv[1:]
    flip = '--flip' in args
    args = [a for a in args if a != '--flip']
    name, files = args[0], args[1:]

    curves = []
    for f in files:
        v, fw, rv = read_sts(f)
        curves += [fw, rv]
    curves = np.array(curves) * (-1 if flip else 1)
    i_mean = np.nanmean(curves, axis=0)
    ok = np.isfinite(i_mean)

    if ok.sum() > SMOOTH:
        didv = np.full_like(i_mean, np.nan)
        didv[ok] = savgol_filter(i_mean[ok], SMOOTH, 2, deriv=1, delta=v[1] - v[0])   # nA/V = nS
    else:
        didv = np.full_like(i_mean, np.nan)

    np.savetxt(f'{name}_sts.csv', np.column_stack([v, i_mean, didv]), delimiter=',',
               header='bias_V,I_mean_nA,dIdV_nS', comments='')

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 3.6))
    for c in curves:
        ax1.plot(v, c, color='0.75', lw=0.6)
    ax1.plot(v, i_mean, color='C0', lw=1.5, label=f'average of {len(curves)} sweeps')
    ax1.set_xlabel('$U$ (V)', fontsize=12); ax1.set_ylabel('$I$ (nA)', fontsize=12)
    ax1.legend(fontsize=9); ax1.grid(alpha=0.3)
    ax2.plot(v, didv, color='C1', lw=1.5)
    ax2.set_xlabel('$U$ (V)', fontsize=12); ax2.set_ylabel('$dI/dU$ (nS)', fontsize=12)
    ax2.grid(alpha=0.3)
    ax3.semilogy(v, np.abs(i_mean), color='C0', lw=1.5)
    ax3.set_xlabel('$U$ (V)', fontsize=12); ax3.set_ylabel('$|I|$ (nA)', fontsize=12)
    ax3.grid(alpha=0.3, which='both')
    fig.tight_layout()
    fig.savefig(f'{name}_sts.png', dpi=200)
    print(f'{len(curves)} curves, U = {v[0]:.4f} .. {v[-1]:.4f} V, '
          f'{ok.sum()} unsaturated points, I = {np.nanmin(i_mean):.2f} .. {np.nanmax(i_mean):.2f} nA')


if __name__ == '__main__':
    main()
