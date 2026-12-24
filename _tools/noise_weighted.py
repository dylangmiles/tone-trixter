"""Noise floor of a dry capture: 20 Hz-20 kHz RMS and A-weighted, with and without the mains harmonics (50 Hz..1 kHz) notched.
Used for Episode 8 "Where the Noise Went" on private/docs/debugging/board2_chA_noise_baseline_2026-11-19/captures/enclosure-0*.wav
Run: private/.venv-ir/bin/python3 -I noise_weighted.py <wav>...
"""
import sys, numpy as np, soundfile as sf
def aw(f):
    f2=f*f; ra=(12194**2*f2**2)/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2))
    return ra/ (ra[np.argmin(abs(f-1000))] if True else 1)
for p in sys.argv[1:]:
    x,sr=sf.read(p); x=x if x.ndim==1 else x[:,0]; n=len(x); w=np.hanning(n)
    X=np.fft.rfft(x*w); f=np.fft.rfftfreq(n,1/sr); P=np.abs(X)**2/(np.sum(w**2))*2/n  # power per bin, sums to mean-square
    band=(f>=20)&(f<=20000)
    notch=np.ones_like(f,bool)
    for h in range(50,1001,50): notch&=~((f>h-1.5)&(f<h+1.5))
    A=aw(np.maximum(f,1e-3))**2
    db=lambda s:10*np.log10(s)
    print(p.split('/')[-1])
    print(f"  20-20k RMS {db(P[band].sum()):.1f}  | hum-notched {db(P[band&notch].sum()):.1f}")
    print(f"  A-weighted {db((P*A)[band].sum()):.1f}  | hum-notched {db((P*A)[band&notch].sum()):.1f}")
