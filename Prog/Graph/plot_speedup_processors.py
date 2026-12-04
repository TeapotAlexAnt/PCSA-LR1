import os
import numpy as np
import matplotlib.pyplot as plt

# Настройка шрифтов для корректного отображения кириллицы
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 1.0

# Исходные экспериментальные данные из файла res.ipynb
# p - число используемых процессоров (потоков OpenMP)
p = np.array([1, 2, 4, 8], dtype=int)

# T_p - измеренное время работы программы (в секундах)
T_p = np.array([25.4796, 16.2212, 8.84942, 6.62246], dtype=float)

# 1. Вычисление ускорения работы программы: S_p = T_1 / T_p
T_1 = T_p[0]
S_p = T_1 / T_p

# 2. Вычисление эффективности распараллеливания: E_p = S_p / p
E_p = S_p / p

# Построение графиков (Пункт 5)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), dpi=200)

# График 1: Ускорение S_p(p)
ax1 = axes[0]
ax1.plot(p, p, "--", color="#888888", linewidth=1.5, label="Идеальное ускорение (S_p = p)")
ax1.plot(p, S_p, "-o", color="#1f77b4", linewidth=2.2, markersize=7, label="Фактическое ускорение S_p")
for x_val, y_val in zip(p, S_p):
    ax1.annotate(f"{y_val:.3f}", (x_val, y_val), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9, fontweight="bold")

ax1.set_xticks(p)
ax1.set_ylim(0.5, 8.5)
ax1.set_xlabel("Число процессоров (потоков), p", fontsize=10)
ax1.set_ylabel("Ускорение, S_p = T_1 / T_p", fontsize=10)
ax1.set_title("а) Зависимость ускорения S_p от числа процессоров p", fontsize=10.5)
ax1.grid(True, linestyle="--", alpha=0.5)
ax1.legend(loc="upper left", fontsize=9)

# График 2: Эффективность E_p(p)
ax2 = axes[1]
ax2.plot(p, np.ones_like(p, dtype=float), "--", color="#888888", linewidth=1.5, label="Идеальная эффективность (E_p = 1)")
ax2.plot(p, E_p, "-s", color="#d95f02", linewidth=2.2, markersize=7, label="Фактическая эффективность E_p")
for x_val, y_val in zip(p, E_p):
    ax2.annotate(f"{y_val:.3f} ({y_val*100:.1f}%)", (x_val, y_val), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5, fontweight="bold")

ax2.set_xticks(p)
ax2.set_ylim(0.0, 1.15)
ax2.set_xlabel("Число процессоров (потоков), p", fontsize=10)
ax2.set_ylabel("Эффективность, E_p = S_p / p", fontsize=10)
ax2.set_title("б) Зависимость эффективности E_p от числа процессоров p", fontsize=10.5)
ax2.grid(True, linestyle="--", alpha=0.5)
ax2.legend(loc="upper right", fontsize=9)

plt.tight_layout()

out_dir = os.path.dirname(os.path.abspath(__file__))
plt.savefig(("plt_speedup_processors.png"), bbox_inches="tight")
plt.close()
print("Saved plt_speedup_processors.png")