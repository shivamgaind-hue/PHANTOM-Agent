"""Strict parser for this dataset's ESP32-S3 HT20, non-STBC layout only."""
import csv
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np

# Each field is ordered 0..31,-32..-1. Exclude DC/guards and the first
# four bytes (LLTF slots 0,+1) even when first_word_invalid is false.
LLTF = np.array([k for k in range(64) if 2 <= k <= 26 or 38 <= k <= 63])
HTLTF = np.array([k for k in range(64) if 1 <= k <= 28 or 36 <= k <= 63])
CARRIERS = np.concatenate((LLTF, 64 + HTLTF))
LAYOUT = dict(channel=6, secondary_channel=0, sig_mode=1, cwb=0, stbc=0, csi_len=256)
HEADER = ['pc_monotonic_ns', 'pc_elapsed_s', 'seq', 'device_timestamp_us',
          'rssi', 'noise_floor', 'channel', 'secondary_channel', 'sig_mode',
          'mcs', 'cwb', 'stbc', 'csi_len', 'first_word_invalid',
          'firmware_dropped', 'csi_data']


@dataclass
class Recording:
    time: np.ndarray
    amplitude: np.ndarray
    quality: dict


def decode_complex(cell):
    # JSON accepts arrays of numbers, never Python code. Bound size before parse.
    if len(cell) > 4096:
        raise ValueError('Oversized CSI cell')
    values = json.loads(cell)
    if (not isinstance(values, list) or len(values) != 256
            or any(type(v) is not int or not -128 <= v <= 127 for v in values)):
        raise ValueError('Expected 256 signed int8 values')
    pairs = np.asarray(values, dtype=np.float64).reshape(128, 2)
    return (pairs[:, 1] + 1j * pairs[:, 0])[CARRIERS]


def load_recording(path):
    times, amplitudes, metadata = [], [], []
    rejected = Counter()
    examples = []
    total = 0
    with open(path, newline='') as f:
        reader = csv.reader(f)
        if next(reader, None) != HEADER:
            raise ValueError(f'{path}: unexpected columns')
        for line, cells in enumerate(reader, 2):
            total += 1
            try:
                if len(cells) != len(HEADER):
                    raise ValueError('column_count')
                row = dict(zip(HEADER, cells))
                meta = {k: int(row[k]) for k in HEADER if k not in ('pc_elapsed_s', 'csi_data')}
                if any(meta[k] != v for k, v in LAYOUT.items()):
                    raise ValueError('unsupported_layout')
                if meta['first_word_invalid'] not in (0, 1):
                    raise ValueError('invalid_validity_flag')
                if any(meta[k] < 0 for k in ('seq', 'device_timestamp_us', 'pc_monotonic_ns', 'firmware_dropped')):
                    raise ValueError('negative_counter')
                t = float(row['pc_elapsed_s'])
                if not np.isfinite(t) or t < 0:
                    raise ValueError('invalid_time')
                if times and (t <= times[-1] or meta['pc_monotonic_ns'] <= metadata[-1]['pc_monotonic_ns']):
                    raise ValueError('nonincreasing_host_time')
                amp = np.abs(decode_complex(row['csi_data']))
                if not np.any(amp):
                    raise ValueError('all_zero_active_csi')
                times.append(t)
                amplitudes.append(amp)
                metadata.append(meta)
            except (ValueError, TypeError, OverflowError) as exc:
                reason = str(exc) if str(exc) in {'column_count', 'unsupported_layout', 'invalid_validity_flag', 'negative_counter', 'invalid_time', 'nonincreasing_host_time', 'all_zero_active_csi'} else 'malformed_values'
                rejected[reason] += 1
                if len(examples) < 5:
                    examples.append({'line': line, 'reason': reason})
    if len(times) < 3:
        raise ValueError(f'{path}: fewer than three usable packets')
    t = np.array(times)
    dt = np.diff(t)
    seq = np.array([r['seq'] for r in metadata], dtype=np.int64)
    device = np.array([r['device_timestamp_us'] for r in metadata], dtype=np.int64)
    host = np.array([r['pc_monotonic_ns'] for r in metadata], dtype=np.int64)
    drops = np.array([r['firmware_dropped'] for r in metadata])
    duration = float(t[-1] - t[0])
    quality = dict(file=Path(path).name, rows=total, usable_packets=len(t),
                   rejected_rows=dict(rejected), rejected_examples=examples,
                   start_s=float(t[0]), end_s=float(t[-1]), duration_s=duration,
                   packet_rate_hz=float((len(t)-1)/duration),
                   spacing_median_s=float(np.median(dt)), spacing_p95_s=float(np.quantile(dt, .95)),
                   spacing_min_s=float(dt.min()), spacing_max_s=float(dt.max()),
                   spacing_std_s=float(dt.std()), gaps_over_250ms=int((dt > .25).sum()),
                   sequence_missing_between_usable=int(np.maximum(np.diff(seq)-1, 0).sum()),
                   sequence_nonincreasing=int((np.diff(seq) <= 0).sum()),
                   device_clock_nonincreasing=int((np.diff(device) <= 0).sum()),
                   host_elapsed_max_error_s=float(np.max(np.abs((host-host[0])/1e9-(t-t[0])))),
                   first_word_invalid_packets=sum(r['first_word_invalid'] for r in metadata),
                   firmware_dropped_first=int(drops[0]), firmware_dropped_last=int(drops[-1]),
                   zero_active_values=int((np.asarray(amplitudes) == 0).sum()),
                   saturated_components_not_checked=True)
    return Recording(t, np.asarray(amplitudes), quality)
