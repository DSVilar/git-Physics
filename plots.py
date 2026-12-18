import matplotlib.pyplot as plt
import numpy as np

n = np.linspace(0, 2*np.pi, 1000)
f = np.sin(n)

plt.plot(n, f, label=r'$\sin(t)$')
plt.legend()
plt.grid(True)

plt.show()