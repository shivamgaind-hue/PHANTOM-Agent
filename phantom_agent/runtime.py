"""Checked batch/stream path for new runs; historical experiment modules stay frozen.

No wire firmware format is inferred here: inputs are already selected amplitudes.
The feature adapter explicitly supports only the documented 107-column layout.
"""
from collections import deque
from dataclasses import dataclass
import hashlib
import io
from importlib.metadata import version
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from .features import FEATURES,window_features
from .loading import load_recording
from .room_calibration import FeatureSchema,RoomBaseline
from .sampling import WindowConfig,uniform_windows
from .spectral import FFTConfig,fft_features


@dataclass(frozen=True)
class FeatureSpec:
    layout_id: str='esp32s3_ht20_107active_v1'
    mode: str='amplitude'
    sampling: WindowConfig=WindowConfig()
    spectral: FFTConfig=FFTConfig()

    def __post_init__(self):
        self.sampling.counts()
        if not self.layout_id or self.mode not in ('amplitude','fft','combined'):
            raise ValueError('Explicit layout and amplitude/fft/combined mode required')
        if tuple(self.spectral.lltf_columns)!=tuple(range(51)) or tuple(self.spectral.htltf_columns)!=tuple(range(51,107)):
            raise ValueError('This adapter requires the declared 51 LLTF + 56 HTLTF columns')
        # Validate bands/tolerances against the actual configured window, even before the first data arrives.
        if self.mode!='amplitude':
            n,_=self.sampling.counts();fft_features(np.arange(n)/self.sampling.fs,np.ones((n,107)),self.sampling.fs,self.spectral)

    @property
    def names(self):
        return tuple((FEATURES if self.mode=='amplitude' else self.spectral.feature_names() if self.mode=='fft' else FEATURES+self.spectral.feature_names()))

    def schema(self):
        cfg=self.sampling;spectral=self.spectral
        settings=dict(mode=self.mode,hop_s=cfg.hop_s,max_gap_s=cfg.max_gap_s,normalization='none',interpolation='linear_point_no_antialias',
            bands_hz=spectral.band_edges_hz,energy_floor=spectral.energy_floor,uniform_rtol=spectral.uniform_rtol,uniform_atol_s=spectral.uniform_atol_s,
            lltf_columns=spectral.lltf_columns,htltf_columns=spectral.htltf_columns)
        return FeatureSchema('runtime_107_v1',self.names,cfg.fs,cfg.window_s,self.layout_id,json.dumps(settings,sort_keys=True))


def checked_amplitudes(time,amplitude,columns=None):
    if np.iscomplexobj(time) or np.iscomplexobj(amplitude):raise ValueError('Convert validated complex CSI to amplitude explicitly')
    t=np.asarray(time,dtype=float);a=np.asarray(amplitude,dtype=float)
    if (t.ndim!=1 or a.ndim!=2 or len(t)!=len(a) or len(t)==0 or a.shape[1]==0
            or not np.isfinite(t).all() or not np.isfinite(a).all() or np.any(a<0) or np.any(np.diff(t)<=0)
            or (columns is not None and a.shape[1]!=columns)):
        raise ValueError('Finite increasing timestamps and nonnegative [time, selected carriers] amplitudes required')
    return t,a


def extract_window(time,amplitude,spec=FeatureSpec()):
    t,a=checked_amplitudes(time,amplitude,107);n,_=spec.sampling.counts()
    if len(t)!=n or not np.allclose(np.diff(t),1/spec.sampling.fs,rtol=spec.spectral.uniform_rtol,atol=spec.spectral.uniform_atol_s):
        raise ValueError('Window length/rate differs from feature schema; resample explicitly first')
    parts=[]
    if spec.mode in ('amplitude','combined'):parts.append(window_features(a))
    if spec.mode in ('fft','combined'):parts.append(fft_features(t,a,spec.sampling.fs,spec.spectral))
    result=np.concatenate(parts)
    if not np.isfinite(result).all():raise ValueError('Feature calculation exceeded finite range')
    return result


def batch_features(time,amplitude,spec=FeatureSpec()):
    t,a=checked_amplitudes(time,amplitude,107)
    from .loading import Recording
    return [(window_t,extract_window(window_t,window_a,spec)) for window_t,window_a in uniform_windows(Recording(t,a,{}),spec.sampling)]


def load_checked_csv(path,max_clock_error_s=.001):
    """Legacy S3 source only; reject conflicting/reset clocks in new workflows."""
    if not np.isfinite(max_clock_error_s) or max_clock_error_s<0:raise ValueError('Nonnegative clock-error tolerance required')
    recording=load_recording(path);checked_amplitudes(recording.time,recording.amplitude,107)
    q=recording.quality
    if q['host_elapsed_max_error_s']>max_clock_error_s or q['sequence_nonincreasing'] or q['device_clock_nonincreasing']:
        raise ValueError('Clock/sequence inconsistency; split or repair acquisition provenance before processing')
    return recording


class UniformWindowStream:
    """Bounded incremental linear interpolation, same anchors/gap rules as batch.

    Emits only after full observation-interval coverage; no end padding. Chunks
    can contain any positive number of packets. A gap discards unfinished windows.
    """
    def __init__(self,config=WindowConfig()):
        self.config=config;self.n,self.hop=config.counts();self._last=None;self._columns=None;self._queue=deque()
        self._anchor=None;self._next_grid=0;self._start=0

    def push(self,time,amplitude):
        t,a=checked_amplitudes(time,amplitude,self._columns)
        if self._last is not None and t[0]<=self._last[0]:raise ValueError('Stream timestamps must increase across chunks')
        if self._columns is None:self._columns=a.shape[1]
        result=[];fs=self.config.fs
        for now,value in zip(t,a):
            if self._last is None or now-self._last[0]>self.config.max_gap_s:
                self._anchor=float(now);self._next_grid=1;self._start=0;self._queue.clear();self._queue.append((0,value.copy()))
            else:
                before,previous=self._last
                while self._anchor+self._next_grid/fs<=now:
                    at=self._anchor+self._next_grid/fs
                    # np.interp uses this slope form; previous packet retained across chunk boundaries.
                    interpolated=previous+(value-previous)/(now-before)*(at-before)
                    if self._next_grid>=self._start:self._queue.append((self._next_grid,interpolated))
                    self._next_grid+=1
            self._last=(float(now),value.copy())
            while self._anchor+self._start/fs+self.config.window_s<=now+1e-9 and self._next_grid>=self._start+self.n:
                samples=list(self._queue)[:self.n]
                if len(samples)!=self.n or samples[0][0]!=self._start:raise ValueError('Stream grid lost window support')
                grid=self._anchor+(self._start+np.arange(self.n))/fs
                result.append((grid,np.array([sample for _,sample in samples])))
                self._start+=self.hop
                while self._queue and self._queue[0][0]<self._start:self._queue.popleft()
        return result


def load_checked_baseline(path,schema):
    """Strict sidecar validation before invoking the historical transform."""
    try:
        base=RoomBaseline.load(Path(path));n=len(schema.names)
        if (base.schema_token!=schema.token() or base.center.shape!=(n,) or base.scale.shape!=(n,)
                or not isinstance(base.environment_id,str) or not base.environment_id or not isinstance(base.link_id,str) or not base.link_id
                or not base.source_sessions or len(set(base.source_sessions))!=len(base.source_sessions)
                or any(not isinstance(s,str) or not s for s in base.source_sessions)
                or not np.isfinite(base.duration_s) or base.duration_s<=0 or base.method!='median_mad_v1'
                or any(type(i)is not int or not 0<=i<n for i in base.floored_features)):
            raise ValueError('Incompatible baseline shape/schema/provenance')
        return base
    except (KeyError,TypeError,IndexError,json.JSONDecodeError) as exc:
        raise ValueError('Malformed baseline sidecar') from exc


def validate_groups(records):
    """Recording/derived-file identity and collection family must have one role."""
    captures={};families={}
    for row in records:
        role=row.get('role');room=row.get('room');capture=row.get('capture_id');family=row.get('collection_group')
        if role not in ('train','development','test','calibration') or not all(isinstance(v,str) and v for v in (room,capture,family)):
            raise ValueError('Explicit room/capture/group/role required')
        if captures.setdefault(capture,(room,family,role))!=(room,family,role) or families.setdefault((room,family),role)!=role:
            raise ValueError('Original capture or collection group crosses roles')
        activity=row.get('activity')
        if role=='calibration' and activity!='empty':raise ValueError('This protocol permits empty-only calibration')
        if activity not in ('empty','stationary','walking'):raise ValueError('Explicit supported activity required')


@dataclass
class CompatibleModel:
    model: object
    spec: FeatureSpec
    calibration_required: bool

    def predict(self,frame,baseline=None,environment_id=None,link_id=None,session_ids=()):
        if not isinstance(frame,pd.DataFrame) or tuple(frame.columns)!=self.spec.names:
            raise ValueError('Named predictive features must match schema order exactly')
        if frame.empty or not np.isfinite(frame.to_numpy(dtype=float)).all():raise ValueError('Nonempty finite predictive features required')
        if self.calibration_required!=(baseline is not None):raise ValueError('Model calibration mode mismatch')
        values=frame
        if baseline is not None:
            transformed=baseline.transform(frame.to_numpy(),self.spec.schema(),environment_id,link_id,session_ids)
            values=pd.DataFrame(transformed,columns=self.spec.names,index=frame.index)
        return self.model.predict(values)


def runtime_versions():
    import sys
    return dict(python=f'{sys.version_info.major}.{sys.version_info.minor}',**{name:version(name) for name in ('numpy','pandas','scipy','scikit-learn','joblib')})


def save_bundle(folder,model,spec,calibration_required=False):
    if type(calibration_required)is not bool or tuple(getattr(model,'feature_names_in_',()))!=spec.names:
        raise ValueError('Fit model using this exact named feature schema')
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=False)
    joblib.dump(model,folder/'model.joblib')
    metadata=dict(format_version=1,schema=spec.schema().token(),calibration_required=calibration_required,
        versions=runtime_versions(),model_sha256=hashlib.sha256((folder/'model.joblib').read_bytes()).hexdigest())
    (folder/'metadata.json').write_text(json.dumps(metadata,indent=2)+'\n')


def load_bundle(folder,spec,calibration_required=False):
    """Trusted local bundles only: hashes detect change, not malicious pickle code."""
    folder=Path(folder);meta=json.loads((folder/'metadata.json').read_text())
    if (meta.get('format_version')!=1 or meta.get('schema')!=spec.schema().token()
            or type(meta.get('calibration_required'))is not bool or type(calibration_required)is not bool
            or meta['calibration_required']!=calibration_required or meta.get('versions')!=runtime_versions()):
        raise ValueError('Model schema/calibration/software version mismatch; use matching environment or retrain a new run')
    data=(folder/'model.joblib').read_bytes()
    if hashlib.sha256(data).hexdigest()!=meta.get('model_sha256'):raise ValueError('Model content hash mismatch')
    model=joblib.load(io.BytesIO(data))
    if tuple(getattr(model,'feature_names_in_',()))!=spec.names:raise ValueError('Saved estimator feature order mismatch')
    return CompatibleModel(model,spec,calibration_required)
