import sys
import numpy as np

c = 300000000
v = 0.95 * c
L = 3000
tau = 2.2e-6

t = L/v

t_m = t * np.sqrt(1-v**2/c**2)

N = np.exp(-t_m / tau)
print(N)