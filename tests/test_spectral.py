"""Numerical and temporal contracts for reusable FFT extraction."""
import unittest

import numpy as np
from scipy.signal import periodogram
from scipy.signal.windows import hann

from phantom_agent.features import window_features, windows
from phantom_agent.loading import Recording
from phantom_agent.sampling import WindowConfig, uniform_windows
from phantom_agent.spectral import FFTConfig, time_spectrum, carrier_descriptors, fft_features


class SpectralTests(unittest.TestCase):
    def test_known_temporal_frequencies_and_rate(self):
        for fs in (20.,25.,40.):
            t=np.arange(round(2*fs))/fs
            a=np.column_stack([10+2*np.sin(2*np.pi*1.5*t),30+3*np.cos(2*np.pi*3*t)])
            f,p,measured=time_spectrum(t,a,fs)
            self.assertAlmostEqual(measured,fs)
            np.testing.assert_allclose(f[np.argmax(p[1:],axis=0)+1],[1.5,3.])
            self.assertAlmostEqual(f[1],.5)

    def test_power_matches_reference_periodogram(self):
        t=np.arange(50)/25
        a=np.column_stack([10+np.sin(2*np.pi*2*t),20+np.cos(2*np.pi*4*t)])
        f,p,fs=time_spectrum(t,a,25)
        ref_f,ref_p=periodogram(a,fs=25,window=hann(50,sym=False),detrend='constant',axis=0,scaling='density')
        np.testing.assert_allclose(f,ref_f,atol=1e-12)
        np.testing.assert_allclose(p,ref_p*.5,atol=1e-12)
        np.testing.assert_allclose(p.sum(axis=0),[.5,.5],atol=1e-12)

    def test_constant_and_near_zero_energy_are_safe(self):
        t=np.arange(50)/25
        for a in [np.ones((50,107))*3.1,np.zeros((50,107)),
                  np.tile((10+1e-8*np.sin(2*np.pi*t))[:,None],(1,107))]:
            feature=fft_features(t,a,25)
            np.testing.assert_array_equal(feature,np.zeros(16))
            self.assertTrue(np.isfinite(feature).all())

    def test_shape_features_are_per_carrier_not_power_weighted(self):
        t=np.arange(50)/25
        a=np.tile((10+np.sin(2*np.pi*3*t))[:,None],(1,107))
        baseline=fft_features(t,a,25)
        changed=a.copy();changed[:,-1]=1e7+1e6*np.sin(2*np.pi*t)
        np.testing.assert_allclose(fft_features(t,changed,25),baseline,atol=1e-10)
        scaled=fft_features(t,a*10+100,25)
        for offset in (0,8):
            np.testing.assert_allclose(scaled[np.array([0,4,5,6,7])+offset],baseline[np.array([0,4,5,6,7])+offset],atol=1e-10)

    def test_bands_and_entropy(self):
        t=np.arange(50)/25
        a=(10+np.sin(2*np.pi*3*t))[:,None]
        f,p,_=time_spectrum(t,a,25)
        d=carrier_descriptors(f,p)
        np.testing.assert_allclose(d[0,4:7].sum(),1,atol=1e-12)
        self.assertGreater(d[0,5],.99)
        self.assertTrue(0<=d[0,-1]<=1)
        with self.assertRaises(ValueError):
            carrier_descriptors(f,p,FFTConfig(band_edges_hz=(2,14)))

    def test_invalid_and_irregular_inputs_rejected(self):
        t=np.arange(50)/25;a=np.ones((50,107))
        for bad in [np.full_like(a,np.nan),np.full_like(a,np.inf),-a,a[:-1],a[0]]:
            with self.assertRaises(ValueError):fft_features(t,bad,25)
        for badt in [t[::-1],np.zeros_like(t),np.r_[t[:25],t[25:]+.02]]:
            with self.assertRaises(ValueError):fft_features(badt,a,25)
        with self.assertRaises(ValueError):fft_features(t,a,20)
        with self.assertRaises(ValueError):fft_features(t[:4],a[:4],25)

    def test_resampling_matches_original_and_does_not_bridge_gap(self):
        t=np.r_[np.arange(0,4.01,.021),np.arange(7,11.01,.019)]
        rec=Recording(t,np.tile((10+np.sin(t))[:,None],(1,107)),{})
        new=list(uniform_windows(rec));old=list(windows(rec))
        self.assertEqual(len(new),len(old))
        for (time,amplitude),(start,features) in zip(new,old):
            self.assertAlmostEqual(time[0],start)
            np.testing.assert_allclose(np.diff(time),.04,atol=1e-12)
            np.testing.assert_allclose(window_features(amplitude),features,atol=1e-12)
            self.assertTrue(time[0]+2<=4.01 or time[0]>=7)

    def test_four_second_grid_and_invalid_settings(self):
        t=np.arange(101)/25;rec=Recording(t,np.ones((101,107)),{})
        window=list(uniform_windows(rec,WindowConfig(window_s=4,hop_s=4)))
        self.assertEqual(len(window),1)
        f,_,_=time_spectrum(*window[0],25)
        self.assertAlmostEqual(f[1],.25)
        for cfg in [WindowConfig(fs=0),WindowConfig(hop_s=.5),WindowConfig(max_gap_s=np.nan)]:
            with self.assertRaises(ValueError):list(uniform_windows(rec,cfg))


if __name__=='__main__':unittest.main()
