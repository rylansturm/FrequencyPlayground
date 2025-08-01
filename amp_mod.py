import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

CARRIER_FREQ = 10e6

def modulate_amplitude(val, t, f_carrier):
    return val * np.cos(2 * np.pi * f_carrier * t)

sample_rate = 22050
duration = 3

t_sampled = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

freq = 440
signal_sampled = np.sin(2 * np.pi * freq * t_sampled)

signal_modulated = np.vectorize(modulate_amplitude)(signal_sampled, t_sampled, CARRIER_FREQ)

plt.plot(t_sampled[:100] * 1000, signal_sampled[:100])
plt.plot(t_sampled[:100] * 1000, signal_modulated[:100])

plt.grid(True)

plt.show()