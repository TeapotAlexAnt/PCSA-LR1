import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 1.0


inter_dir = "LR1/Prog/MKR"

def load_layer(filepath, target_time=99.0):
    """Чтение координат (x, y) и температуры T для заданного момента времени t."""
    xs, ys, temps = [], [], []
    with open(filepath, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 4:
                t = float(parts[0])
                if abs(t - target_time) < 1e-5:
                    xs.append(float(parts[1]))
                    ys.append(float(parts[2]))
                    temps.append(float(parts[3]))
                elif t > target_time + 0.5:
                    break
    return np.array(xs), np.array(ys), np.array(temps)

def load_point_history(filepath, target_x=150.0, target_y=150.0):
    """Чтение зависимости температуры T(t) в контрольной точке (150, 150)."""
    best_x, best_y, min_d = target_x, target_y, 1e10
    with open(filepath, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 4:
                t, x, y = float(parts[0]), float(parts[1]), float(parts[2])
                if t > 0.0:
                    break
                d = (x - target_x) ** 2 + (y - target_y) ** 2
                if d < min_d:
                    min_d = d
                    best_x, best_y = x, y

    times, temps = [], []
    with open(filepath, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 4:
                t, x, y, temp = float(parts[0]), float(parts[1]), float(parts[2]), float(parts[3])
                if abs(x - best_x) < 1e-4 and abs(y - best_y) < 1e-4:
                    times.append(t)
                    temps.append(temp)
    return np.array(times), np.array(temps)

# График нагрева контрольной точки (150, 150) во времени
t1, T_exp10 = load_point_history(os.path.join(inter_dir, "edumma_lab_2025_rk6_64b_antonovaa_lab2_res1.txt"))
t2, T_imp10 = load_point_history(os.path.join(inter_dir, "edumma_lab_2025_rk6_64b_antonovaa_lab2_res2.txt"))
t3, T_exp5  = load_point_history(os.path.join(inter_dir, "edumma_lab_2025_rk6_64b_antonovaa_lab2_res3.txt"))
t4, T_imp5  = load_point_history(os.path.join(inter_dir, "edumma_lab_2025_rk6_64b_antonovaa_lab2_res4.txt"))

fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=200)
ax.plot(t1, T_exp10, "-", color="#1f77b4", linewidth=2.0, label="Явный метод (h = 10 мм), t(40°C) = 14 с")
ax.plot(t2, T_imp10, "--", color="#d95f02", linewidth=2.0, label="Неявный метод (h = 10 мм), t(40°C) = 15 с")
ax.plot(t3, T_exp5, "-", color="#2ca02c", linewidth=1.8, label="Явный метод (h = 5 мм), t(40°C) = 14 с")
ax.plot(t4, T_imp5, ":", color="#9467bd", linewidth=2.2, label="Неявный метод (h = 5 мм), t(40°C) = 14 с")
ax.axhline(40.0, color="#444444", linestyle="-.", linewidth=1.2, label="Целевая температура T = 40 °C")
ax.axvline(14.0, color="#888888", linestyle=":", linewidth=1.2)

ax.set_xlabel("Время моделирования t, с", fontsize=10)
ax.set_ylabel("Температура T в точке (150, 150), °C", fontsize=10)
ax.set_title("Динамика нагрева контрольной точки (150, 150) при моделировании МКР", fontsize=10.5)
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend(loc="lower right", fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(inter_dir, "plot_item7_point_history.png"), bbox_inches="tight")
plt.close()
print("Saved plot_item7_heatmaps.png and plot_item7_point_history.png")