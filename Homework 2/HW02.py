import matplotlib.pyplot as plt
import numpy as np


def intrinsic_carriers(temp, mn, mp, eg):
    cm3 = (
        2 * ((2 * np.pi * k_j * temp) / (h**2)) ** (3 / 2) * (mn * mp) ** (3 / 4) * 1e-6
    )

    ni = cm3 * np.exp(-eg / (2 * k_ev * temp))

    return ni


k_j = 1.38e-23
k_ev = 8.62e-5
h = 6.626e-34
m0 = 9.1e-31

materials = {
    "Si": {"mn_m0": 1.1, "mp_m0": 1.229, "Eg": 1.11},
    "Ge": {"mn_m0": 0.55, "mp_m0": 0.576, "Eg": 0.67},
    "GaAs": {"mn_m0": 0.067, "mp_m0": 0.526, "Eg": 1.43},
}

t = np.linspace(250, 500, 1000)
inv_t = 1000 / t

t_room = 300

plt.figure(figsize=(7, 10))

for mat, params in materials.items():
    mn = params["mn_m0"] * m0
    mp = params["mp_m0"] * m0
    eg = params["Eg"]

    ni = intrinsic_carriers(t, mn, mp, eg)

    plt.plot(inv_t, ni, label=mat, linewidth=2)

    ni_room = intrinsic_carriers(t_room, mn, mp, eg)

    plt.plot(1000 / t_room, ni_room, "ko")
    plt.annotate(
        f"{mat} 300K:\n{ni_room:.1e} cm$^{{-3}}$",
        xy=(1000 / t_room, ni_room),
        xytext=(10, 10),
        textcoords="offset points",
        verticalalignment="center",
    )


plt.yscale("log")
plt.ylim(1e6, 1e16)
plt.xlim(2, 4)
plt.xlabel("1000 / T (K$^{{-1}}$)", fontsize=12)
plt.ylabel("Intrinsic Carrier Concentration, $n_i$ (cm$^{{-3}}$)", fontsize=12)
plt.title("Intrinsic Carrier Concentration vs. Inverse Temperature", fontsize=14)
plt.grid(True, which="both", axis="y")
plt.grid(True, which="major", axis="x")
plt.legend(fontsize=12)
plt.tight_layout()
plt.savefig('./intrinsic_carrier_concentration.png')
plt.show()
