"""Explicit per-room/per-link feature calibration; no implicit online adaptation."""
from dataclasses import dataclass
import json

import numpy as np


@dataclass(frozen=True)
class FeatureSchema:
    extractor_version: str
    names: tuple[str,...]
    sampling_hz: float
    window_s: float
    layout_id: str
    feature_settings_json: str='{}'

    def __post_init__(self):
        if (not self.extractor_version or not self.layout_id or not self.names or len(set(self.names))!=len(self.names)
                or not np.isfinite(self.sampling_hz) or self.sampling_hz<=0 or not np.isfinite(self.window_s) or self.window_s<=0
                or not isinstance(json.loads(self.feature_settings_json),dict)):
            raise ValueError('Complete, unique, valid feature schema and JSON settings are required')

    def token(self):
        return json.dumps(dict(extractor=self.extractor_version,names=self.names,fs=self.sampling_hz,
                               window=self.window_s,layout=self.layout_id,settings=json.loads(self.feature_settings_json)),sort_keys=True)


@dataclass
class RoomBaseline:
    environment_id: str
    link_id: str
    schema_token: str
    center: np.ndarray
    scale: np.ndarray
    floored_features: list[int]
    source_sessions: tuple[str,...]
    duration_s: float
    method: str='median_mad_v1'

    def transform(self,x,schema,environment_id,link_id,evaluation_sessions=()):
        if (schema.token()!=self.schema_token or environment_id!=self.environment_id or link_id!=self.link_id):
            raise ValueError('Calibration/schema/environment/link mismatch')
        if set(evaluation_sessions)&set(self.source_sessions):
            raise ValueError('Calibration recording reused for evaluation')
        x=np.asarray(x,dtype=float)
        if x.ndim!=2 or x.shape[1]!=len(self.center) or not np.isfinite(x).all():raise ValueError('Invalid feature matrix')
        try:
            with np.errstate(over='raise',divide='raise',invalid='raise'):
                result=(x-self.center)/self.scale
        except FloatingPointError as exc:
            raise ValueError('Calibrated features exceed finite numerical range') from exc
        if not np.isfinite(result).all():raise ValueError('Nonfinite calibrated feature')
        return result

    def save(self,path):
        data=dict(environment_id=self.environment_id,link_id=self.link_id,schema_token=self.schema_token,
            center=self.center.tolist(),scale=self.scale.tolist(),floored_features=self.floored_features,
            source_sessions=self.source_sessions,duration_s=self.duration_s,method=self.method)
        path.write_text(json.dumps(data,indent=2)+'\n')

    @classmethod
    def load(cls,path):
        data=json.loads(path.read_text());data['center']=np.array(data['center']);data['scale']=np.array(data['scale'])
        if not np.isfinite(data['center']).all() or not np.isfinite(data['scale']).all() or np.any(data['scale']<=0):
            raise ValueError('Invalid saved baseline')
        data['source_sessions']=tuple(data['source_sessions']);return cls(**data)


def fit_empty_baseline(x,schema,environment_id,link_id,session_ids,allowed_calibration_sessions,
                       evaluation_sessions=(),duration_s=None,scale_floor=1e-3,min_windows=3,occupancy_labels=None):
    """Fit only explicitly permitted, separately annotated empty-session features.

    Caller must verify empty labels. The API cannot infer that a room is empty.
    Duration is metadata from real disjoint window coverage, never row count/fs.
    """
    x=np.asarray(x,dtype=float)
    if occupancy_labels is None or len(occupancy_labels)!=len(x) or any(label!='empty' for label in occupancy_labels):
        raise ValueError('Explicit empty annotations are required; stationary is not empty')
    ids=tuple(session_ids)
    floor=np.broadcast_to(np.asarray(scale_floor,dtype=float),(len(schema.names),))
    if (x.ndim!=2 or x.shape[1]!=len(schema.names) or len(x)!=len(ids) or len(x)<min_windows
            or not np.isfinite(x).all() or not np.isfinite(floor).all() or np.any(floor<=0)):
        raise ValueError('Invalid/insufficient calibration features or scale floor')
    if (not environment_id or not link_id or not set(ids)<=set(allowed_calibration_sessions)
            or set(ids)&set(evaluation_sessions)):
        raise ValueError('Unapproved calibration sessions or overlap with evaluation')
    if duration_s is None or not np.isfinite(duration_s) or duration_s<=0:raise ValueError('Measured calibration duration required')
    center=np.median(x,axis=0);mad=1.4826*np.median(np.abs(x-center),axis=0)
    return RoomBaseline(environment_id,link_id,schema.token(),center,np.maximum(mad,floor),
                        np.flatnonzero(mad<floor).tolist(),tuple(sorted(set(ids))),float(duration_s))


def assert_environment_split(train,development,test):
    groups=[set(train),set(development),set(test)]
    if any(not g for g in groups) or any(groups[i]&groups[j] for i,j in [(0,1),(0,2),(1,2)]):
        raise ValueError('Train/development/test must be nonempty, disjoint physical environment IDs')
