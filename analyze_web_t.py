import numpy as np
import matplotlib.pyplot as plt
from numpy.polynomial import Polynomial

np.random.seed(3)

data = np.genfromtxt('data/web_traffic.tsv', delimiter='\t')
print(data[:10])
print(data.shape)

x = data[:,0]
y = data[:,1]
print('Количеств испорченных значений:', np.sum(np.isnan(y)))

x = x[~np.isnan(y)]
y = y[~np.isnan(y)]

plt.scatter(x,y, s=10)
plt.title("Веб-трафик за последний месяц")
plt.xlabel("Время")
plt.ylabel("Посещений в час")
plt.xticks([w*7*24 for w in range(10)], ["неделя %i" %w for w in range(10)])
plt.autoscale(tight=True)
plt.grid(True, linestyle='-', color='r')
#plt.show()

fp1, residuals, rank, sv, rcond = np.polyfit(x, y, 1, full=True)
print("Параметры модели:", fp1)
print("Среднеквадратичная ошибка:", residuals)

f1 = np.poly1d(fp1)
fx = np.linspace(min(x), max(x), 100)
plt.plot(fx, f1(fx), linewidth=4, color='r')
#plt.show()

fp2 = np.polyfit(x, y, 2)
print(fp2)
f2 = np.poly1d(fp2)
plt.plot(fx, f2(fx), linewidth=4, color='g')
#plt.show()

fp3 = Polynomial.fit(x, y, 3)
fp10 = Polynomial.fit(x, y, 10)
fp35 = Polynomial.fit(x, y, 35)

plt.plot(fx, fp3(fx), linewidth=4, color='purple')
plt.plot(fx, fp10(fx), linewidth=4, color='cyan')
plt.plot(fx, fp35(fx), linewidth=4, color='magenta')
plt.show()
