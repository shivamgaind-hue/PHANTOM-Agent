"""Uniform sampling within short-gap segments; six transparent features."""
import numpy as np

FEATURES = [f'{field}_{stat}' for field in ('lltf', 'htltf')
            for stat in ('mean', 'std', 'mean_absolute_change')]


def window_features(amplitude):
    out = []
    for field in (amplitude[:, :51], amplitude[:, 51:]):
        # Compute temporal statistics per carrier, then average across carriers.
        out.extend([float(field.mean()), float(field.std(axis=0).mean()),
                    float(np.abs(np.diff(field, axis=0)).mean())])
    return np.array(out)


def windows(recording, fs=25., window_s=2., hop_s=2., max_gap_s=.25):
    if not all(np.isfinite(x) and x > 0 for x in (fs, window_s, hop_s, max_gap_s)):
        raise ValueError('Sampling and window settings must be finite and positive')
    n, hop = round(window_s*fs), round(hop_s*fs)
    if n < 2 or hop < 1 or not np.isclose(n, window_s*fs) or not np.isclose(hop, hop_s*fs):
        raise ValueError('Window and hop must be whole sample counts; window needs >=2 samples')
    t, amp = recording.time, recording.amplitude
    boundaries = np.r_[0, np.flatnonzero(np.diff(t) > max_gap_s)+1, len(t)]
    for a, b in zip(boundaries[:-1], boundaries[1:]):
        if b-a < 2:
            continue
        # Grid is anchored to the first packet in each continuous segment.
        count = int(np.floor((t[b-1]-t[a])*fs + 1e-8)) + 1
        grid = t[a] + np.arange(count)/fs
        uniform = np.column_stack([np.interp(grid, t[a:b], amp[a:b, k]) for k in range(amp.shape[1])])
        for start in range(0, len(grid)-n+1, hop):
            # Demand coverage of the full [start, start+window_s) interval.
            if grid[start] + window_s > t[b-1] + 1e-9:
                continue
            yield float(grid[start]), window_features(uniform[start:start+n])
