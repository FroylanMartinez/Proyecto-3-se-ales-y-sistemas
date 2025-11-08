import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter, freqz

# Generar una señal mixta (seno de baja y alta frecuencia)
fs = 1000  # Frecuencia de muestreo
t = np.arange(0, 1, 1/fs)
x = np.sin(2*np.pi*50*t) + 0.5*np.sin(2*np.pi*200*t)

# Diseño de filtro pasa bajas Butterworth
orden = 4
fc = 100  # Frecuencia de corte
b, a = butter(orden, fc/(fs/2), btype='low')
y = lfilter(b, a, x)

# Gráfica señal original y filtrada
plt.figure(figsize=(10, 5))
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title("Señal original")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(2, 1, 2)
plt.plot(t, y, color='r')
plt.title("Señal filtrada (pasa bajas)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.tight_layout()
plt.show()
# --- Filtro pasa bandas Butterworth ---
fc_baja = 50    # Frecuencia de corte baja (Hz)
fc_alta = 150   # Frecuencia de corte alta (Hz)
b_band, a_band = butter(orden, [fc_baja/(fs/2), fc_alta/(fs/2)], btype='band')
y_band = lfilter(b_band, a_band, x)

# Gráfica señal original y filtrada (pasa bandas)
plt.figure(figsize=(10, 5))
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title("Señal original")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(2, 1, 2)
plt.plot(t, y_band, color='m')
plt.title("Señal filtrada (pasa bandas)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.tight_layout()
plt.show()
# --- Filtro pasa bandas Butterworth ---
fc_baja = 50   # Frecuencia de corte baja (Hz)
fc_alta = 150  # Frecuencia de corte alta (Hz)
b_band, a_band = butter(orden, [fc_baja/(fs/2), fc_alta/(fs/2)], btype='band')
y_band = lfilter(b_band, a_band, x)

# Gráfica señal original y filtrada (pasa bandas)
plt.figure(figsize=(10, 5))
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title("Señal original")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(2, 1, 2)
plt.plot(t, y_band, color='r')
plt.title("Señal filtrada (pasa bandas)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.tight_layout()
plt.show()# --- Filtro pasa altas Butterworth ---
fc_alta = 100  # Frecuencia de corte (Hz)
b_high, a_high = butter(orden, fc_alta/(fs/2), btype='high')
y_high = lfilter(b_high, a_high, x)

# Gráfica señal original y filtrada (pasa altas)
plt.figure(figsize=(10, 5))
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title("Señal original")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(2, 1, 2)
plt.plot(t, y_high, color='g')
plt.title("Señal filtrada (pasa altas)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.tight_layout()
plt.show()
