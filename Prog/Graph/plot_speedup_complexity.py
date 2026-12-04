import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 1.0

# Сложность задачи W определяется общим числом узло-шагов МКР:
W = np.array([8.88e6, 4.825e9, 9.861e10], dtype=float)  # сложность в узло-шагах

# Значения ускорения S_p при различной сложности задачи W для p = 2, 4, 8 потоков
S_p2 = np.array([0.62, 1.28, 1.57])
S_p4 = np.array([0.22, 1.75, 2.88])
S_p8 = np.array([0.07, 0.98, 3.85])

fig, ax = plt.subplots(figsize=(11.2, 4.5), dpi=200)

# График 1: Ускорение от сложности W (при изменении шага сетки h)
ax.plot(W, S_p2, "-o", color="#1f77b4", linewidth=2.0, markersize=7, label="p = 2 потока")
ax.plot(W, S_p4, "-s", color="#2ca02c", linewidth=2.0, markersize=7, label="p = 4 потока")
ax.plot(W, S_p8, "-^", color="#d95f02", linewidth=2.0, markersize=7, label="p = 8 потоков")
for w_val, s2_val in zip(W, S_p2):
    ax.annotate(f"{s2_val:.2f}", (w_val, s2_val), color="#1f77b4", textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5, fontweight="bold")
for w_val, s4_val in zip(W, S_p4):
    ax.annotate(f"{s4_val:.2f}", (w_val, s4_val), color="#2ca02c", textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5, fontweight="bold")
for w_val, s8_val in zip(W, S_p8):
    ax.annotate(f"{s8_val:.2f}", (w_val, s8_val), color="#d95f02", textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5, fontweight="bold")

ax.set_xscale("log")
ax.set_ylim(-0.1, 4.6)
ax.set_xlabel("Сложность задачи W (число узло-шагов, лог. шкала)", fontsize=9.5)
ax.set_ylabel("Ускорение, S_p", fontsize=10)
ax.set_title("Зависимость ускорения от сложности W (шаг сетки h = 10, 2.5, 1.5)", fontsize=10)
ax.axhline(1.0, color="#444444", linestyle="-.", linewidth=1.2, label="Порог ускорения (S_p = 1)")
ax.grid(True, which="both", linestyle="--", alpha=0.5)
ax.legend(loc="upper left", fontsize=9)

plt.tight_layout()

plt.savefig(("plt_speedup_complexity.png"), bbox_inches="tight")
plt.close()
print("Saved plt_speedup_complexity.png")