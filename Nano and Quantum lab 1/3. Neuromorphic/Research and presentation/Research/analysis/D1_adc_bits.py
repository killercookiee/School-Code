import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
N=np.array([16,32,64,128,256,512,1024,2048])
fig,ax=plt.subplots(figsize=(6.2,3.6))
for K,M,c in [(1,1,'#1F4E79'),(1,5,'#B03A2E'),(4,4,'#1E7B4B'),(8,4,'#C8741A')]:
    b=np.ceil(np.log2((2**K-1)*(2**M-1)*N))
    ax.plot(N,b,'o-',color=c,label=f'{K}-bit input, {M}-bit weight')
ax.set_xscale('log',base=2); ax.set_xlabel('rows summed on one bit line, N'); ax.set_ylabel('ADC bits for lossless readout')
ax.axhline(8,color='grey',ls=':',lw=1); ax.text(17,8.3,'8 bit',color='grey',fontsize=8)
ax.grid(alpha=.3); ax.legend(fontsize=8,frameon=False); fig.tight_layout()
fig.savefig('/Users/killercookie/neuro_ws/Research/figures/D1/own_adc_bits.png',dpi=200)
print(np.ceil(np.log2((2**1-1)*(2**5-1)*256)), np.ceil(np.log2(1*1*256)))
