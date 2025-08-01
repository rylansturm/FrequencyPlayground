import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

sample_rate = 22050
duration = 5e-3

t_continuous = np.linspace(0, duration, int(sample_rate * 100 * duration), endpoint=False)
t_sampled = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

freq_nyquist = sample_rate / 2
freq_sampled = freq_nyquist + 200
signal_continous = np.sin(2 * np.pi * freq_sampled * t_continuous)
signal_sampled = np.sin(2 * np.pi * freq_sampled * t_sampled)

playback_duration = 2.0
t_playback = np.linspace(0, playback_duration, int(sample_rate * playback_duration), endpoint=False)
signal_playback = np.sin(2 * np.pi * freq_sampled * t_playback)

signal_playback = 0.5 * signal_playback.astype(np.float32)

print('playing')
sd.play(signal_playback, samplerate=sample_rate)
sd.wait()

plt.figure(figsize=(10,4))

plt.plot(t_continuous * 1000, signal_continous, label = f'{freq_sampled} Hz', alpha=0.6)
plt.stem(t_sampled * 1000, signal_sampled, linefmt='r-', markerfmt='ro', basefmt=' ', label=f'Sampled at {sample_rate} Hz')

plt.xlabel('Time (ms)')
plt.ylabel('Amplitude')
plt.title(f'Sine Wave near Nyquist Frequency ({freq_nyquist} Hz) Sampled at {sample_rate} Hz')

plt.grid(True)
plt.legend()

plt.show()