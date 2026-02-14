import matplotlib.pyplot as plt
import numpy as np

# Problem 1

boltzman_ev = 8.617333262e-5

fermiFunc = lambda e, ef, t: (1 + np.exp((e - ef) / (boltzman_ev * t))) ** -1

fermi_level = 1
temperature = 300

x = np.linspace(0, 2, 1000)

plt.figure(figsize=(10, 7))
plt.plot(x, fermiFunc(x, fermi_level, temperature))
plt.grid(axis="both", alpha=0.5)
plt.title(r"Fermi-Dirac Function - $E_{F}=1$eV $T=300$K")
plt.ylabel("Probability of occupation")
plt.xlabel("Electron energy (eV)")
plt.savefig("Fermi-Dirac_Function.png", dpi=300)
plt.show()

# Problem 3

t1 = 300
ni1 = 1.5e10

t2 = 400
ni2 = 5.0e12

lhs = np.log(ni2 / ni1)

temp = 1.5 * np.log(t2 / t1)

inv_t_diff = (1 / t1) - (1 / t2)

bandgap = (lhs - temp) * (2 * boltzman_ev) / inv_t_diff

print(f"Bandgap:\t{bandgap:.4f}")

t_vec = np.linspace(t1, t2, 1000)
ni_model = (
    ni1
    * (t_vec / t1) ** 1.5
    * np.exp(-(bandgap / (2 * boltzman_ev)) * (1.0 / t_vec - 1.0 / t1))
)

plt.figure(figsize=(10, 7))
plt.semilogy(1000 / t_vec, ni_model, 'b-')
plt.semilogy(1000/t1, ni1, 'r*')
plt.semilogy(1000/t2, ni2, 'r*')
plt.xlabel('1000 / T ($K^{-1}$)')
plt.ylabel('$n_i$ ($cm^{-3}$)')
plt.title(f"Intrinsic Carrier Concentration of Si (Eg - {bandgap:.3f} eV)")
plt.grid(True)
plt.savefig("Intrinsic-carrier-concentration.png", dpi=300)
plt.show()
