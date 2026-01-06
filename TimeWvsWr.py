import numpy as np
import matplotlib.pyplot as plt
import math
from matplotlib import colors

# ------------------ Parameters ------------------
ball_radius = 20        # mm
hole_radius = 80        # mm
r_allow = hole_radius - ball_radius

RPM_range = np.arange(1, 101)
wheel_radius_range = np.arange(1, 300)

time_window_ms = np.zeros((len(wheel_radius_range), len(RPM_range)))

# ------------------ Analytical solution ------------------
for i, R in enumerate(wheel_radius_range):

    C = 1 - (r_allow**2) / (2 * R**2)

    if C > 1:
        continue
    elif C < -1:
        delta_theta = 2 * math.pi
    else:
        theta_max = math.acos(C)
        delta_theta = 2 * theta_max

    for j, RPM in enumerate(RPM_range):
        omega = RPM * 2 * math.pi / 60
        time_window_ms[i, j] = 1000 * delta_theta / omega

# ------------------ Mask values below 100 ms ------------------
threshold = 100.0  # ms
time_masked = np.ma.masked_less(time_window_ms, threshold)

# ------------------ Plot ------------------
RPM_mesh, R_mesh = np.meshgrid(RPM_range, wheel_radius_range)

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

norm = colors.LogNorm(
    vmin=threshold,
    vmax=time_masked.max()
)

surf = ax.plot_surface(
    RPM_mesh,
    R_mesh,
    time_masked,
    cmap='viridis',
    norm=norm,
    edgecolor='none'
)

ax.set_xlabel('RPM')
ax.set_ylabel('Wheel Radius (mm)')
ax.set_zlabel('Time Window (ms)')
ax.set_title('Time Window vs RPM and Wheel Radius')

cbar = fig.colorbar(surf, ax=ax, shrink=0.6)
cbar.set_label('Time Window (ms, log scale)')

plt.show()
