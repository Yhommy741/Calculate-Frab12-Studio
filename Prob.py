import math
import numpy as np
import matplotlib.pyplot as plt

# =========================================================
# Geometry (mm)
# =========================================================
wheel_radius = 850.0      # Wheel radius (mm)
hole_radius = 60.0        # Hole radius (mm)
ball_radius = 20.0        # Ball radius (mm)

# Allowable center offset for ball to fit
r_allow = hole_radius - ball_radius

# =========================================================
# Error models
# =========================================================
sigma_xy = 50            # Std dev of ball landing position (mm)
sigma_t = 0.05           # Std dev of timing error (seconds)

# =========================================================
# Simulation parameters
# =========================================================
RPMs = np.arange(1, 101)  # RPM range
N = 20000                 # Monte-Carlo shots per RPM

probabilities = []

# =========================================================
# Monte-Carlo simulation
# =========================================================
for RPM in RPMs:
    omega = RPM * 2 * math.pi / 60  # rad/s

    # ---- Random errors ----
    dx = np.random.normal(0, sigma_xy, N)
    dy = np.random.normal(0, sigma_xy, N)
    dt = np.random.normal(0, sigma_t, N)

    # ---- Actual ball landing position ----
    x = wheel_radius + dx
    y = dy

    # ---- Convert position error to angular error ----
    theta_ball = np.arctan2(y, x)

    # ---- Timing error -> angular rotation of hole ----
    theta_time = omega * dt

    # ---- Total angular mismatch ----
    delta_theta = theta_ball - theta_time

    # ---- Arc error at wheel radius ----
    arc_error = wheel_radius * np.abs(delta_theta)

    # ---- Success condition ----
    success = arc_error <= r_allow

    # ---- Probability ----
    probabilities.append(np.mean(success))

# =========================================================
# Plot result
# =========================================================
plt.figure(figsize=(8, 5))
plt.plot(RPMs, probabilities, linewidth=2)
plt.xlabel("RPM")
plt.ylabel("Probability of Ball Entering Hole")
plt.title("Monte-Carlo Simulation: Probability vs RPM")
plt.ylim(0, 1.05)
plt.grid(True)
plt.show()
