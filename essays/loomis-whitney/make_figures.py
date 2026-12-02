"""Draws shadows.svg: an ellipsoid and its three coordinate-plane shadows.

Run from this folder:  python make_figures.py
Figures are ordinary files; keep the script that made each one next to it.
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

center = np.array([2.4, 2.2, 2.0])
radii = np.array([1.5, 1.0, 0.8])
L = 4.4  # box size

fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(projection="3d")
ax.view_init(elev=22, azim=-58)

# The solid K.
u, v = np.mgrid[0:2 * np.pi:60j, 0:np.pi:30j]
x = center[0] + radii[0] * np.cos(u) * np.sin(v)
y = center[1] + radii[1] * np.sin(u) * np.sin(v)
z = center[2] + radii[2] * np.cos(v)
ax.plot_surface(x, y, z, color="#4a7fb0", alpha=0.85, linewidth=0, shade=True)

# Its three shadows, drawn on the far walls of the box.
t = np.linspace(0, 2 * np.pi, 100)
shadow_color = "#b03a2e"
walls = {
    "yz": [np.full_like(t, 0.0), center[1] + radii[1] * np.cos(t), center[2] + radii[2] * np.sin(t)],
    "xz": [center[0] + radii[0] * np.cos(t), np.full_like(t, L), center[2] + radii[2] * np.sin(t)],
    "xy": [center[0] + radii[0] * np.cos(t), center[1] + radii[1] * np.sin(t), np.full_like(t, 0.0)],
}
for xs, ys, zs in walls.values():
    poly = Poly3DCollection([list(zip(xs, ys, zs))], alpha=0.35,
                            facecolor=shadow_color, edgecolor=shadow_color, linewidth=1)
    ax.add_collection3d(poly)

ax.set_xlim(0, L); ax.set_ylim(0, L); ax.set_zlim(0, L)
ax.set_box_aspect((1, 1, 1), zoom=1.12)
ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
ax.set_xlabel("x", labelpad=-12); ax.set_ylabel("y", labelpad=-12); ax.set_zlabel("z", labelpad=-12)
for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
    pane.set_facecolor((0.96, 0.96, 0.96, 1.0))
    pane.set_edgecolor("#cccccc")

fig.savefig("shadows.svg", bbox_inches="tight", pad_inches=0.02, transparent=True)
print("wrote shadows.svg")
