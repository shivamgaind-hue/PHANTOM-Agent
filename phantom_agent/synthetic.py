"""Original deterministic fixtures; contains no third-party measurements."""
import csv
import json

import numpy as np

from .loading import HEADER


def write_csi_csv(path, duration_s=12., packet_hz=50.):
    """Documented S3 fixture layout only, not a claim about a physical board."""
    times=np.arange(round(duration_s*packet_hz)+1)/packet_hz
    with path.open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(HEADER)
        for seq,t in enumerate(times):
            imaginary=np.rint(20+5*np.sin(2*np.pi*2*t+np.arange(128)*.03)).astype(int)
            real=np.rint(30+7*np.cos(2*np.pi*2*t+np.arange(128)*.03)).astype(int)
            payload=np.column_stack([imaginary,real]).ravel().tolist()
            writer.writerow([1_000_000_000+round(t*1e9),t,seq,round(t*1e6),-60,-99,6,0,1,7,0,0,256,seq%2,0,json.dumps(payload)])
    return times
