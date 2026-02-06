import matplotlib.pyplot as plt
import numpy as np

boltzman_ev = 8.617333262E-5

fermiFunc = lambda e, ef, t: (1 + np.exp((e - ef) / (boltzman_ev * t))) ** -1

fermi_level = 1
temperature = 300

x = np.linspace(0, 2, 1000)

plt.figure(figsize=(10,7))
plt.plot(x, fermiFunc(x, fermi_level, temperature))
plt.grid(axis="both", alpha=0.5)
plt.title(r"Fermi-Dirac Function - $E_{F}=1$eV $T=300$K")
plt.ylabel("Probability of occupation")
plt.xlabel("Electron energy (eV)")
plt.savefig("Fermi-Dirac_Function.png", dpi=300)
plt.show()