
import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal

num_obj = [2]
den_obj = [3, 4, 1]

t = np.linspace(0, 20, 1000)

# Функція моделювання системи
def simulate(Kp, Ki, Kd):
    num_reg = [Kd, Kp, Ki]
    den_reg = [1, 0]

    num_open = np.polymul(num_reg, num_obj)
    den_open = np.polymul(den_reg, den_obj)

    den_closed = np.polyadd(den_open, num_open)

    system = signal.TransferFunction(num_open, den_closed)
    return signal.step(system, T=t)

# 1. Дослідження P-регулятора
plt.figure(figsize=(9, 5))

for Kp in np.arange(0.5, 5.5, 0.5):
    t, y = simulate(Kp, 0, 0.3)
    plt.plot(t, y, label=f'Kp={Kp:.1f}')

plt.title('Дослідження P-регулятора')
plt.xlabel('Час (с)')
plt.ylabel('Вихідний сигнал')
plt.grid()
plt.legend()
plt.show()

# 2. Дослідження PI-регулятора
t, y = simulate(2.0, 0.5, 0)

plt.figure(figsize=(9, 5))
plt.plot(t, y, label='PI-регулятор')
plt.axhline(1, color='r', linestyle='--')
plt.title('Дослідження PI-регулятора')
plt.xlabel('Час (с)')
plt.ylabel('Вихідний сигнал')
plt.grid()
plt.legend()
plt.show()

# 3. Дослідження PID-регулятора
t, y = simulate(2.0, 0.5, 0.5)

plt.figure(figsize=(9, 5))
plt.plot(t, y, label='PID-регулятор')
plt.axhline(1, color='r', linestyle='--')
plt.title('Дослідження PID-регулятора')
plt.xlabel('Час (с)')
plt.ylabel('Вихідний сигнал')
plt.grid()
plt.legend()
plt.show()
