
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.fft import rfft, rfftfreq
from time_domain_features import compute_time_features
from iso_severity import iso_10816_severity
from utils import save_plot

df=pd.read_csv("data/signal_50_150.csv")
signal=df["acceleration"].values
fs=10000
N=len(signal)
freqs=rfftfreq(N,1/fs)
fft_vals=rfft(signal)
plt.figure(figsize=(10,5))
plt.plot(freqs,abs(fft_vals))
plt.title("FFT Spectrum")
plt.xlabel("Hz")
plt.ylabel("Amplitude")
save_plot("results/fft_plot.png")
plt.close()
plt.figure(figsize=(10,5))
plt.plot(df["time"],signal)
plt.title("Time Waveform")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (g)")
save_plot("results/time_waveform.png")
plt.close()
features=compute_time_features(signal)
severity=iso_10816_severity(features["RMS"])
print("ISO Severity:",severity)
out=features.copy(); out["ISO_Severity"]=severity
pd.DataFrame([out]).to_csv("results/features_with_severity.csv",index=False)
