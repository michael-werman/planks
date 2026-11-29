"""Figure for Paper I, Section 2: the test measure (uniform on S^2, height uniform by Archimedes) with a
horizontal slab and a tilted slab of the same half-width. Output: paper1/figures/fig2_testmeasure.png"""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans'})
fig = plt.figure(figsize=(7.2, 3.4))
def sphere(ax):
    u, w = np.mgrid[0:2*np.pi:80j, 0:np.pi:40j]
    ax.plot_wireframe(np.cos(u)*np.sin(w), np.sin(u)*np.sin(w), np.cos(w), color='0.85', linewidth=0.4)
    ax.quiver(0, 0, 0, 0, 0, 1.35, color='k', arrow_length_ratio=0.08, linewidth=1.2)
    ax.text(0.05, 0.05, 1.42, '$v$', fontsize=12)
    ax.set_box_aspect((1, 1, 1)); ax.set_axis_off(); ax.view_init(elev=14, azim=35)
def band(ax, normal, m, eps, color):
    normal = np.asarray(normal, float); normal /= np.linalg.norm(normal)
    pts = np.random.default_rng(0).normal(size=(60000, 3)); pts /= np.linalg.norm(pts, axis=1)[:, None]
    sel = np.abs(pts @ normal - m) <= eps
    ax.scatter(*pts[sel].T, s=0.6, color=color, alpha=0.6)
ax1 = fig.add_subplot(1, 2, 1, projection='3d'); sphere(ax1); band(ax1, [0, 0, 1], 0.35, 0.08, 'tab:blue')
ax1.set_title('slab normal to $v$: mass $\\propto$ width', fontsize=10)
ax2 = fig.add_subplot(1, 2, 2, projection='3d'); sphere(ax2); band(ax2, [np.sin(1.1), 0, np.cos(1.1)], 0.2, 0.08, 'tab:red')
ax2.set_title('tilted slab: same width, uses tilt budget', fontsize=10)
plt.tight_layout(); out = 'paper1/figures/fig2_testmeasure.png'; plt.savefig(out, dpi=200, bbox_inches='tight')
# 3D axes leave empty margins: trim white rows and columns, keeping a small border.
from PIL import Image
im = Image.open(out).convert('RGB'); a = np.asarray(im); dark = (a < 245).any(axis=2)
rows, cols = np.where(dark.any(axis=1))[0], np.where(dark.any(axis=0))[0]
b = 12
im.crop((max(cols[0]-b, 0), max(rows[0]-b, 0), min(cols[-1]+b, a.shape[1]), min(rows[-1]+b, a.shape[0]))).save(out)
print('ok')
