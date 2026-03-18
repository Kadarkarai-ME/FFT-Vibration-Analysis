
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.fft import rfft, rfftfreq
from time_domain_features import compute_time_features
from utils import save_plot

# Load sample data
df = pd.read_csv("data/example_signal.csv")
signal = df["acceleration"].values
fs = 10000

N = len(signal)
fft_vals = rfft(signal)
freqs = rfftfreq(N, 1/fs)

plt.figure(figsize=(10,5))
plt.plot(freqs, np.abs(fft_vals))
plt.title("FFT Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
save_plot("results/fft_plot.png")
plt.close()

plt.figure(figsize=(10,5))
plt.plot(df["time"], signal)
plt.title("Time Waveform")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (g)")
save_plot("results/time_waveform.png")
plt.close()

features = compute_time_features(signal)
pd.DataFrame([features]).to_csv("results/features.csv", index=False)
