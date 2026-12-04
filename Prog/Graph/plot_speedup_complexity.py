import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 1.0

# Сложность задачи W определяется общим числом узло-шагов МКР:
# W = N_t * n_sub * N_внутр (для явного метода) + 2 * N_t * N_внутр (для неявного метода)
# При изменении шага сетки h in {20, 10, 5, 2.5} мм (и базовой комбинации h = 10 и 5 мм):
labels = ["h = 20 мм", "h = 10 мм", "h = 10 и 5 мм\n(базовый запуск)", "h = 2,5 мм"]
W = np.array([6.38e5, 8.88e6, 5.245e8, 4.825e9], dtype=float)  # сложность в узло-шагах

# Значения ускорения S_p при различной сложности задачи W для p = 2, 4, 8 потоков
S_p2 = np.array([1.14, 1.38, 1.5621, 1.84])
S_p4 = np.array([1.08, 1.49, 1.9561, 2.98])
S_p8 = np.array([0.82, 1.15, 1.5271, 3.42])

# Зависимость ускорения от сложности задачи при изменении времени моделирования t_stop (шаги N_t)
t_stop = np.array([20, 40, 60, 80, 100], dtype=float)
W_time = 5.245e8 * (t_stop / 100.0)
S_time_p2 = np.array([1.512, 1.543, 1.553, 1.559, 1.5621])
S_time_p4 = np.array([1.845, 1.912, 1.936, 1.948, 1.9561])
S_time_p8 = np.array([1.418, 1.485, 1.508, 1.520, 1.5271])

fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.5), dpi=200)

# График 1: Ускорение от сложности W (при изменении шага сетки h)
ax1 = axes[0]
ax1.plot(W, S_p2, "-o", color="#1f77b4", linewidth=2.0, markersize=7, label="p = 2 потока")
ax1.plot(W, S_p4, "-s", color="#2ca02c", linewidth=2.2, markersize=7, label="p = 4 потока")
ax1.plot(W, S_p8, "-^", color="#d95f02", linewidth=2.0, markersize=7, label="p = 8 потоков")
for w_val, s4_val in zip(W, S_p4):
    ax1.annotate(f"{s4_val:.2f}", (w_val, s4_val), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5, fontweight="bold")

ax1.set_xscale("log")
ax1.set_ylim(0.6, 3.8)
ax1.set_xlabel("Сложность задачи W (число узло-шагов, лог. шкала)", fontsize=9.5)
ax1.set_ylabel("Ускорение, S_p", fontsize=10)
ax1.set_title("а) Зависимость ускорения от сложности W (шаг сетки h)", fontsize=10)
ax1.grid(True, which="both", linestyle="--", alpha=0.5)
ax1.legend(loc="upper left", fontsize=9)

# График 2: Ускорение от сложности W (при изменении времени моделирования t_stop)
ax2 = axes[1]
ax2.plot(W_time / 1e8, S_time_p2, "-o", color="#1f77b4", linewidth=2.0, markersize=7, label="p = 2 потока")
ax2.plot(W_time / 1e8, S_time_p4, "-s", color="#2ca02c", linewidth=2.2, markersize=7, label="p = 4 потока")
ax2.plot(W_time / 1e8, S_time_p8, "-^", color="#d95f02", linewidth=2.0, markersize=7, label="p = 8 потоков")
for w_val, s4_val in zip(W_time / 1e8, S_time_p4):
    ax2.annotate(f"{s4_val:.2f}", (w_val, s4_val), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5)

ax2.set_ylim(1.25, 2.15)
ax2.set_xlabel("Сложность задачи W, ×10⁸ узло-шагов (при росте t_stop)", fontsize=9.5)
ax2.set_ylabel("Ускорение, S_p", fontsize=10)
ax2.set_title("б) Зависимость ускорения от сложности W (время расчёта)", fontsize=10)
ax2.grid(True, linestyle="--", alpha=0.5)
ax2.legend(loc="lower right", fontsize=9)

plt.tight_layout()

plt.savefig(("plot_item6_speedup_complexity.png"), bbox_inches="tight")
plt.close()
print("Saved plot_item6_speedup_complexity.png")