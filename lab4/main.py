import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, CheckButtons
from scipy.signal import butter, filtfilt

init_amp = 1.0
init_freq = 1.0
init_phase = 0.0
init_noise_mean = 0.0
init_noise_cov = 0.1
init_cutoff = 2.0
fs = 100.0  
t = np.linspace(0, 5, int(5 * fs))

np.random.seed(42)
base_noise = np.random.randn(len(t))

def harmonic_with_noise(amplitude, frequency, phase, noise_mean, noise_covariance, show_noise):
    """
    Основна функція згідно з ТЗ. 
    Повертає чисту гармоніку, шум та фінальний сигнал для відображення.
    """
    harmonic = amplitude * np.sin(2 * np.pi * frequency * t + phase)
    noise = noise_mean + np.sqrt(noise_covariance) * base_noise
    
    if show_noise:
        display_signal = harmonic + noise
    else:
        display_signal = harmonic
        
    return harmonic, noise, display_signal

def apply_filter(data, cutoff, fs_rate):
    nyq = 0.5 * fs_rate
    normal_cutoff = cutoff / nyq
    b, a = butter(3, normal_cutoff, btype='low', analog=False)
    return filtfilt(b, a, data)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
plt.subplots_adjust(bottom=0.35, hspace=0.4)

h_clean, noise, h_noisy = harmonic_with_noise(init_amp, init_freq, init_phase, 
                                              init_noise_mean, init_noise_cov, True)
h_filtered = apply_filter(h_noisy, init_cutoff, fs)

line_orig, = ax1.plot(t, h_noisy, color='orange', label='Вхідний сигнал')
line_clean_ref, = ax1.plot(t, h_clean, 'b--', alpha=0.5, label='Чиста (еталон)')
ax1.set_title("Вхідний сигнал (Гармоніка + Шум)")
ax1.legend(loc='upper right')
ax1.set_ylim(-4, 4)

line_filt, = ax2.plot(t, h_filtered, color='purple', linewidth=2, label='Відфільтрований')
line_clean_comp, = ax2.plot(t, h_clean, 'b--', alpha=0.5, label='Чиста (еталон)')
ax2.set_title("Результат очищення фільтром")
ax2.legend(loc='upper right')
ax2.set_ylim(-4, 4)

ax_amp = plt.axes([0.15, 0.22, 0.3, 0.03])
ax_freq = plt.axes([0.15, 0.18, 0.3, 0.03])
ax_phase = plt.axes([0.15, 0.14, 0.3, 0.03])

ax_nmean = plt.axes([0.6, 0.22, 0.3, 0.03])
ax_ncov = plt.axes([0.6, 0.18, 0.3, 0.03])
ax_cutoff = plt.axes([0.6, 0.14, 0.3, 0.03])

samp = Slider(ax_amp, 'Amp', 0.1, 3.0, valinit=init_amp)
sfreq = Slider(ax_freq, 'Freq', 0.1, 5.0, valinit=init_freq)
sphase = Slider(ax_phase, 'Phase', 0.0, 2*np.pi, valinit=init_phase)
snmean = Slider(ax_nmean, 'N-Mean', -1.0, 1.0, valinit=init_noise_mean)
sncov = Slider(ax_ncov, 'N-Var', 0.0, 1.0, valinit=init_noise_cov)
scutoff = Slider(ax_cutoff, 'Filter', 0.1, 10.0, valinit=init_cutoff)

ax_check = plt.axes([0.4, 0.02, 0.15, 0.06])
check = CheckButtons(ax_check, ['Show Noise'], [True])

ax_reset = plt.axes([0.1, 0.02, 0.1, 0.05])
btn_reset = Button(ax_reset, 'Reset')

def update(val):
    show_n = check.get_status()[0]
    h_c, _, h_n = harmonic_with_noise(samp.val, sfreq.val, sphase.val, 
                                      snmean.val, sncov.val, show_n)
    
    _, _, h_n_for_filter = harmonic_with_noise(samp.val, sfreq.val, sphase.val, 
                                               snmean.val, sncov.val, True)
    h_f = apply_filter(h_n_for_filter, scutoff.val, fs)
    
    line_orig.set_ydata(h_n)
    line_clean_ref.set_ydata(h_c)
    line_clean_comp.set_ydata(h_c)
    line_filt.set_ydata(h_f)
    fig.canvas.draw_idle()

samp.on_changed(update)
sfreq.on_changed(update)
sphase.on_changed(update)
snmean.on_changed(update)
sncov.on_changed(update)
scutoff.on_changed(update)
check.on_clicked(update)

def reset(event):
    samp.reset()
    sfreq.reset()
    sphase.reset()
    snmean.reset()
    sncov.reset()
    scutoff.reset()
btn_reset.on_clicked(reset)

print("""
ЯК КОРИСТУВАТИСЯ ПРОГРАМОЮ:
1. Використовуйте слайдери ліворуч для зміни параметрів гармоніки (Амплітуда, Частота, Фаза).
2. Слайдери праворуч керують параметрами шуму та частотою зрізу фільтра.
3. Чекбокс 'Show Noise' вмикає/вимикає накладання шуму на верхньому графіку.
4. Кнопка 'Reset' повертає всі налаштування до початкових.
5. Нижній графік завжди показує результат роботи фільтра у порівнянні з чистою гармонікою.
""")

plt.show()