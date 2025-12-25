import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


# Функція

def f(x):
    return x**2

a = 0
b = 2

# Метод Монте-Карло

N = 200_000
y_max = f(b)

x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, y_max, N)

inside = y_rand <= f(x_rand)

integral_mc = (b - a) * y_max * np.mean(inside)

print("Monte Carlo інтеграл:", integral_mc)

# Перевірка через SciPy quad

integral_quad, error = spi.quad(f, a, b)

print("Інтеграл (quad):", integral_quad)
print("Оцінка похибки quad:", error)

# Аналітичне значення (для порівняння)

integral_analytic = (b**3 - a**3) / 3

print("Аналітичний інтеграл:", integral_analytic)

# Графік

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

plt.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b, 200)
iy = f(ix)
plt.fill_between(ix, iy, color='gray', alpha=0.3)

plt.axvline(a, linestyle='--', color='gray')
plt.axvline(b, linestyle='--', color='gray')

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Метод Монте-Карло та перевірка через quad')
plt.grid()
plt.show()
