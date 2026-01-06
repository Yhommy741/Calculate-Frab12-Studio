import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import math

# ---------------- Parameters ----------------
ball_radius = 20          # mm
hole_radius = 80          # mm
wheel_radius = 160        # mm
RPM = 2                  # change this
omega = RPM * 2 * math.pi / 60  # rad/s

ball_center = np.array([160.0, 0.0])

dt = 0.02                 # time step (seconds)

# ---------------- Figure ----------------
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-250, 250)
ax.set_ylim(-250, 250)
ax.set_title(f"Ball & Rotating Hole (RPM = {RPM})")

# Ball
ball = plt.Circle(ball_center, ball_radius, color='blue', alpha=0.6)
ax.add_patch(ball)

# Hole (animated)
hole = plt.Circle((wheel_radius, 0), hole_radius, fill=False, linewidth=3)
ax.add_patch(hole)

# Wheel center
ax.plot(0, 0, 'ko')

theta = 0.0

# ---------------- Animation function ----------------
def update(frame):
    global theta
    theta += omega * dt

    hole_center = np.array([
        wheel_radius * np.cos(theta),
        wheel_radius * np.sin(theta)
    ])

    hole.center = hole_center

    # Check if ball fully inside hole
    dist = np.linalg.norm(ball_center - hole_center)
    if dist + ball_radius <= hole_radius:
        hole.set_edgecolor('green')
    else:
        hole.set_edgecolor('red')

    return hole,

ani = FuncAnimation(fig, update, frames=600, interval=dt*1000)
plt.show()
