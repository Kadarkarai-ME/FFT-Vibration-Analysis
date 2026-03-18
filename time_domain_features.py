
import numpy as np
from scipy.stats import kurtosis

def compute_time_features(signal):
    features = {}
    features["RMS"] = np.sqrt(np.mean(signal**2))
    features["Peak"] = np.max(np.abs(signal))
    features["Peak-to-Peak"] = np.ptp(signal)
    features["Crest Factor"] = features["Peak"] / features["RMS"]
    features["Kurtosis"] = kurtosis(signal)
    return features
