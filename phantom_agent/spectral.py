"""Time-axis FFT features for uniformly sampled CSI amplitude windows."""
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class FFTConfig:
    band_edges_hz: tuple = (2., 5.)
    energy_floor: float = 1e-12
    uniform_rtol: float = 1e-6
    uniform_atol_s: float = 1e-9
    lltf_columns: tuple = tuple(range(51))
    htltf_columns: tuple = tuple(range(51,107))

    def feature_names(self):
        stats=['dominant_hz']+[f'log_band_power_{i}' for i in range(3)]+[f'relative_band_power_{i}' for i in range(3)]+['entropy']
        return [f'fft_{field}_{stat}' for field in ('lltf','htltf') for stat in stats]


def time_spectrum(time, amplitude, expected_fs=None, config=FFTConfig()):
    """Return Hz and one-sided amplitude²/bin, columns=carriers; FFT axis=0.

    This API deliberately rejects irregular windows: resample explicitly first.
    DC is kept in this returned spectrum for inspection; features exclude it.
    """
    t=np.asarray(time,dtype=float)
    a=np.asarray(amplitude,dtype=float)
    if (t.ndim!=1 or a.ndim!=2 or a.shape[0]!=len(t) or len(t)<8 or a.shape[1]<1
            or not np.isfinite(t).all() or not np.isfinite(a).all() or np.any(a<0)):
        raise ValueError('Expected >=8 finite samples, nonnegative amplitude, shape [time, carriers]')
    if not np.isfinite(config.energy_floor) or config.energy_floor<=0:
        raise ValueError('Energy floor must be finite and positive')
    if (not np.isfinite(config.uniform_rtol) or not 0<=config.uniform_rtol<=1e-3
            or not np.isfinite(config.uniform_atol_s) or not 0<=config.uniform_atol_s<=1e-6):
        raise ValueError('Invalid uniform-spacing tolerance')
    dt=np.diff(t)
    spacing=float(np.median(dt))
    if spacing<=0 or not np.allclose(dt,spacing,rtol=config.uniform_rtol,atol=config.uniform_atol_s):
        raise ValueError('FFT requires strictly increasing, uniformly spaced time samples')
    fs=1./spacing
    if expected_fs is not None and (not np.isfinite(expected_fs) or expected_fs<=0 or not np.isclose(fs,expected_fs,rtol=1e-6,atol=1e-8)):
        raise ValueError('Measured sample spacing disagrees with configured sample rate')
    n=len(t)
    taper=.5-.5*np.cos(2*np.pi*np.arange(n)/n)  # periodic Hann
    centered=a-a.mean(axis=0,keepdims=True)
    with np.errstate(over='raise',invalid='raise',divide='raise'):
        try:
            transform=np.fft.rfft(centered*taper[:,None],axis=0)
            power=np.abs(transform)**2/(n*np.sum(taper**2))
            if n%2==0:power[1:-1]*=2
            else:power[1:]*=2
        except FloatingPointError as exc:
            raise ValueError('Amplitude magnitude exceeds safe spectral range') from exc
    frequency=np.fft.rfftfreq(n,d=spacing)
    if not np.isfinite(power).all():
        raise ValueError('Nonfinite spectrum')
    return frequency,power,fs


def carrier_descriptors(frequency,power,config=FFTConfig()):
    """Eight descriptors per carrier; normalized spectra never share energy."""
    edges=np.asarray(config.band_edges_hz,dtype=float)
    if edges.shape!=(2,) or not np.isfinite(edges).all() or not 0<edges[0]<edges[1]<frequency[-1]+1e-9:
        raise ValueError('Need two increasing positive band edges below the highest FFT bin')
    # Snap floating grid arithmetic at fixed band edges; do not duplicate bins.
    f=frequency.copy()
    for edge in edges:
        f[np.isclose(f,edge,rtol=0,atol=1e-8)]=edge
    p=power[1:]
    f=f[1:]
    energy=p.sum(axis=0)
    active=energy>config.energy_floor
    relative=np.divide(p,energy[None,:],out=np.zeros_like(p),where=active[None,:])
    peak=f[np.argmax(p,axis=0)]
    peak=np.where(active,peak,0.)
    masks=[f<edges[0],(f>=edges[0])&(f<edges[1]),f>=edges[1]]
    if any(not np.any(mask) for mask in masks):
        raise ValueError('Every frequency band must contain at least one nonzero bin')
    band_power=np.array([p[mask].sum(axis=0) for mask in masks])
    log_power=np.log1p(band_power)
    rel_power=np.array([relative[mask].sum(axis=0) for mask in masks])
    entropy=-(relative*np.log(np.maximum(relative,np.finfo(float).tiny))).sum(axis=0)/np.log(len(f))
    descriptors=np.column_stack([peak,log_power.T,rel_power.T,entropy])
    descriptors[~active]=0.
    return descriptors


def fft_features(time, amplitude, expected_fs=None, config=FFTConfig()):
    f,p,_=time_spectrum(time,amplitude,expected_fs,config)
    descriptors=carrier_descriptors(f,p,config)
    groups=[np.asarray(config.lltf_columns),np.asarray(config.htltf_columns)]
    columns=np.concatenate(groups)
    if (any(len(group)==0 for group in groups) or not np.issubdtype(columns.dtype,np.integer)
            or columns.min()<0 or columns.max()>=amplitude.shape[1] or len(np.unique(columns))!=len(columns)):
        raise ValueError('Field column groups must be nonempty, unique valid integer indices')
    return np.concatenate([np.median(descriptors[group],axis=0) for group in groups])
