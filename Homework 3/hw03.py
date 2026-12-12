import matplotlib.pyplot as plt
import numpy as np

N_d = 2.0e15
delta_EHP = 4.0e14
tau = 5.0e-6
n_i = 1.0e10

n0 = N_d
p0 = (n_i**2) / n0
delta_n0 = delta_EHP
delta_p0 = delta_EHP

t_max_s = 5 * tau
t_s = np.linspace(0, t_max_s, 200)

t_us = t_s * 1.0e6

p_t = p0 + delta_p0 * np.exp(-t_s / tau)

n_t = n0 + delta_n0 * np.exp(-t_s / tau)

fig, ax = plt.subplots(figsize=(8, 8))

ax.semilogy(t_us, n_t, label="$n(t)$ (majority carriers)", color="black", linewidth=2)
ax.semilogy(
    t_us,
    p_t,
    label="$p(t)$ (minority carriers)",
    color="blue",
    linewidth=2,
    linestyle="--",
)

ax.set_xlim(0, t_max_s * 1.0e6)
y_min = 1.0e12
y_max = 1.0e16
ax.set_ylim(y_min, y_max)

ax.set_xlabel("Time $t$ (µs)", fontsize=12)
ax.set_ylabel("Carrier concentration ($\\text{cm}^{-3}$)", fontsize=12)
ax.set_title(
    "Decay of Excess Carriers in n-type Si", fontsize=14, fontweight="bold", pad=15
)

ax.grid(True, which="both", linestyle="--", linewidth=0.5)

ax.legend(fontsize=11, loc="best")

plt.tight_layout()
plt.savefig("carrier_decay_plot.png", dpi=300)
