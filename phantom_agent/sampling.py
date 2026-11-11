"""Reusable gap-aware uniform amplitude windows, matching the original baseline."""
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class WindowConfig:
    fs: float=25.
    window_s: float=2.
    hop_s: float=2.
    max_gap_s: float=.25

    def counts(self):
        values=(self.fs,self.window_s,self.hop_s,self.max_gap_s)
        if not all(np.isfinite(x) and x>0 for x in values):
            raise ValueError('Sampling/window settings must be finite and positive')
        n,hop=round(self.window_s*self.fs),round(self.hop_s*self.fs)
        if n<8 or hop<1 or not np.isclose(n,self.window_s*self.fs) or not np.isclose(hop,self.hop_s*self.fs):
            raise ValueError('Window/hop require whole sample counts; FFT windows require >=8 samples')
        return n,hop


def uniform_windows(recording,config=WindowConfig()):
    n,hop=config.counts()
    t=np.asarray(recording.time,dtype=float)
    a=np.asarray(recording.amplitude,dtype=float)
    if (t.ndim!=1 or len(t)<2 or a.ndim!=2 or len(a)!=len(t) or a.shape[1]==0
            or not np.isfinite(t).all() or not np.isfinite(a).all() or np.any(a<0)
            or np.any(np.diff(t)<=0)):
        raise ValueError('Invalid recording: finite increasing time and nonnegative amplitude required')
    boundaries=np.r_[0,np.flatnonzero(np.diff(t)>config.max_gap_s)+1,len(t)]
    for left,right in zip(boundaries[:-1],boundaries[1:]):
        if right-left<2:continue
        count=int(np.floor((t[right-1]-t[left])*config.fs+1e-8))+1
        grid=t[left]+np.arange(count)/config.fs
        uniform=np.column_stack([np.interp(grid,t[left:right],a[left:right,k]) for k in range(a.shape[1])])
        for start in range(0,len(grid)-n+1,hop):
            if grid[start]+config.window_s>t[right-1]+1e-9:continue
            yield grid[start:start+n],uniform[start:start+n]
