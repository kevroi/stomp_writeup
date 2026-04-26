from matplotlib import style
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d


class Arrow3D(FancyArrowPatch):
    def __init__(self, xs, ys, zs, *args, **kwargs):
        super().__init__((0, 0), (0, 0), *args, **kwargs)
        self._verts3d = xs, ys, zs

    def do_3d_projection(self, renderer=None):
        xs, ys, zs = self._verts3d
        xs2d, ys2d, zs2d = proj3d.proj_transform(xs, ys, zs, self.axes.M)
        self.set_positions((xs2d[0], ys2d[0]), (xs2d[1], ys2d[1]))
        return min(zs2d)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
        "mathtext.fontset": "stix",
        "text.usetex": False,
        "axes.titlesize": 16,
        "axes.labelsize": 14,
    }
)

# ── cylinder parameters ───────────────────────────────────────────────────────
r = 1.0

phi_min, phi_max = -np.pi, np.pi
z_min,   z_max   = -8.0,   8.0

phi_vals = np.linspace(phi_min, phi_max, 200)

# ── figure ────────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(6, 6), facecolor="white")
ax  = fig.add_subplot(111, projection="3d")
ax.set_facecolor("white")

# ── full cylinder: light grey wireframe ───────────────────────────────────────
wire_kw = dict(color="#bbbbbb", lw=0.7, alpha=0.7)

# for z_ring in np.linspace(z_min, z_max, 6):
#     ax.plot(r*np.cos(phi_vals), r*np.sin(phi_vals),
#             np.full_like(phi_vals, z_ring), **wire_kw)

# for phi_line in np.linspace(phi_min, phi_max, 13)[:-1]:
#     ax.plot([r*np.cos(phi_line)]*2, [r*np.sin(phi_line)]*2,
#             [z_min, z_max], **wire_kw)

# top border ring (aligned with axis stubs)
ax.plot(r*np.cos(phi_vals), r*np.sin(phi_vals),
        np.full_like(phi_vals, z_max* 0.77), color="#555555", lw=1.2,
        linestyle=(0, (5, 4)))

# bottom border ring (aligned with axis stubs)
ax.plot(r*np.cos(phi_vals), r*np.sin(phi_vals),
        np.full_like(phi_vals, z_min*1.12), color="#555555", lw=1.2,
        linestyle=(0, (5, 4)))

# vertical silhouette edges of the cylinder
azim_rad = np.deg2rad(35)
for phi_edge in [azim_rad + np.pi/2, azim_rad - np.pi/2]:
    ax.plot([r*np.cos(phi_edge)]*2, [r*np.sin(phi_edge)]*2,
            [z_min*1.12, z_max*0.77], color="#555555", lw=1.2,
            linestyle=(0, (5, 4)))

# ── curved rectangular patch ─────────────────────────────────────────────────
p_phi_min, p_phi_max = np.pi/2,  0.0
p_z_min,   p_z_max   = -3.0,      3.0
r_patch = 0.7

p_phi_vals = np.linspace(p_phi_min, p_phi_max, 120)

# white fill so the patch reads clearly against the wireframe
P_PHI, P_Z = np.meshgrid(np.linspace(p_phi_min, p_phi_max, 60),
                          np.linspace(p_z_min,   p_z_max,   30))
ax.plot_surface(r_patch*np.cos(P_PHI), r_patch*np.sin(P_PHI), P_Z,
                color="white", alpha=1.0,
                linewidth=0, antialiased=True, zorder=4)

# bold black outline
patch_kw = dict(color="black", lw=2.2, zorder=10)

for z_edge in [p_z_min, p_z_max]:            # top & bottom curved arcs
    ax.plot(r_patch*np.cos(p_phi_vals), r_patch*np.sin(p_phi_vals),
            np.full_like(p_phi_vals, z_edge), **patch_kw)

for phi_edge in [p_phi_min, p_phi_max]:       # left & right vertical edges
    ax.plot([r_patch*np.cos(phi_edge)]*2, [r_patch*np.sin(phi_edge)]*2,
            [p_z_min, p_z_max], **patch_kw)

# ── wobbly trajectory path on the patch ───────────────────────────────────────
phi_margin = 0.12
z_margin = 0.4
path_phi_lo = p_phi_max + phi_margin
path_phi_hi = p_phi_min - phi_margin
path_z_lo = p_z_min + z_margin
path_z_hi = p_z_max - z_margin

t_path = np.linspace(0, 0.8, 300)
path_phi = path_phi_lo + (path_phi_hi - path_phi_lo) * t_path \
           + 0.1 * np.sin(3 * np.pi * t_path)
path_z = path_z_lo + (path_z_hi - path_z_lo) * t_path \
         + 0.6 * np.sin(4.5 * np.pi * t_path) + 0.3 * np.sin(6 * np.pi * t_path)

path_x = r_patch * np.cos(path_phi)
path_y = r_patch * np.sin(path_phi)

end = len(t_path) - 8
ax.plot(path_x[:end], path_y[:end], path_z[:end], color="#2266bb", lw=1.8, zorder=12)

a = Arrow3D(
    [path_x[end - 6], path_x[end]],
    [path_y[end - 6], path_y[end]],
    [path_z[end - 6], path_z[end]],
    arrowstyle="-|>", color="#2266bb", lw=1.8, mutation_scale=16, zorder=12,
)
ax.add_artist(a)

# ── coordinate-axis arrows ────────────────────────────────────────────────────
ax_len = 1.55
z_base = z_min * 1.12
arrow_style = dict(
    arrowstyle="-|>", color="#555555", lw=1.2, mutation_scale=14, zorder=10
)

neg_len = 0.35

# x-axis
a = Arrow3D([-neg_len, ax_len], [0, 0], [z_base, z_base], **arrow_style)
ax.add_artist(a)

# y-axis
a = Arrow3D([0, 0], [-neg_len, ax_len], [z_base, z_base], **arrow_style)
ax.add_artist(a)

# theta-dot axis split into below/above the patch so surface occludes it
z_bottom = z_min * 1.30
margin = 2.1
a = Arrow3D([0, 0], [0, 0], [z_bottom, p_z_min - 1.8],
            arrowstyle="-", color="#555555", lw=1.2, mutation_scale=14, zorder=1)
ax.add_artist(a)
a = Arrow3D([0, 0], [0, 0], [p_z_max - 2.0, z_max*0.65], **arrow_style)
ax.add_artist(a)

# axis labels: x on the y-axis arrow tip, y on the x-axis arrow tip
ax.text(ax_len + 0.15, -0.12, z_base, r"$x$",
        fontsize=24, color="#444444", ha="left", va="center")
ax.text(0.0, ax_len + 0.05, z_base, r"$y$",
        fontsize=24, color="#444444", ha="left", va="center")
ax.text(0.0, 0.0, z_max*0.7, r"$\dot{\theta}$",
        fontsize=24, color="#1a1a1a", ha="center")

# for z_tick in [-8, -4, 0, 4, 8]:
#     ax.text(-1.22, 0.0, z_tick, str(z_tick),
#             fontsize=9, color="#555555", ha="right", va="center")

# ── axes limits & view ────────────────────────────────────────────────────────
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(z_min*1.1, z_max*1.1)
ax.set_axis_off()
ax.view_init(elev=18, azim=35)

plt.savefig("plots/pendulum_statespace.pdf", dpi=300,
            bbox_inches="tight", facecolor="white")
plt.savefig("plots/pendulum_statespace.png", dpi=300,
            bbox_inches="tight", facecolor="white")
print("Saved.")