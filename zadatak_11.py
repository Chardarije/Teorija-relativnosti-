import numpy as np

c=3e8
m=9.1e-31
MeV = 1.602e-13

E0= m * c**2 / MeV
E=1.5

v=np.sqrt(1- (E0/ E)**2)
p=np.sqrt(E**2 - E0**2)
print(f"v={v:.2f}c")
print(f"p={p:.2f}MeV/c")