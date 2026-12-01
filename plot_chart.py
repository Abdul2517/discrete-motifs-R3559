import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def plot_zscores(z_a, z_b, R, dept_a, dept_b, out_path):
    assert len(z_a) == 13 and len(z_b) == 13
    x = list(range(1, 14))
    w = 0.38
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.bar([k - w / 2 for k in x], z_a, w, label=f"Dept {dept_a} (A)", color="#2b6cb0")
    ax.bar([k + w / 2 for k in x], z_b, w, label=f"Dept {dept_b} (B)", color="#dd6b20")
    ax.axhline(2, color="black", linestyle="--", linewidth=1, label="Z = +2 (motif threshold)")
    ax.axhline(-2, color="black", linestyle="--", linewidth=1, label="Z = -2 (anti-motif threshold)")
    ax.axhline(0, color="gray", linewidth=0.6)
    top = max(max(z_a), max(z_b), 2) + 0.5
    bot = min(min(z_a), min(z_b), -2) - 0.5
    ax.set_ylim(bot, top)
    ax.set_xticks(x)
    ax.set_xlabel("Triad class (1-13)")
    ax.set_ylabel("Z-score")
    ax.set_title(f"Triad motif Z-scores, Dept {dept_a} vs Dept {dept_b} (R = {R})")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=4, fontsize=9, frameon=False)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

if __name__ == "__main__":
    import random
    random.seed(0)
    za = [random.uniform(-6, 8) for _ in range(13)]
    zb = [random.uniform(-6, 8) for _ in range(13)]
    plot_zscores(za, zb, 3559, 11, 5, "dummy_chart.png")
    print("dummy chart written")
