import math
import numpy as np

# ------------------ Geometry ------------------
ball_diameter = 40     # mm
ball_radius = ball_diameter / 2

hole_radius = 60       # mm
wheel_radius = 850     # mm

r_allow = hole_radius - ball_radius

# ------------------ Analytical window ------------------
C = 1 - (r_allow**2) / (2 * wheel_radius**2)

if C > 1:
    delta_theta = 0.0
elif C < -1:
    delta_theta = 2 * math.pi
else:
    delta_theta = 2 * math.acos(C)

# ------------------ RPM sweep ------------------
for RPM in range(1, 51):

    omega = RPM * 2 * math.pi / 60   # rad/s
    time_in_hole = delta_theta / omega  # seconds

    print(
        f"RPM {RPM:3d} | "
        f"Allowable Window Time {time_in_hole:.3f} s | "
        f"Delaytime Allowable Error ± {1000*time_in_hole/2:.3f} ms"
    )
