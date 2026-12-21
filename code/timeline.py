import io
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from IPython.display import SVG, display


def timeline(events, width=45, fontsize=12):
    """Draw a vertical timeline from a list of (year, description) pairs."""
    fig, ax = plt.subplots(figsize=(6, 0.9 * len(events)))
    ax.axvline(0, color="gray")
    for row, (year, text) in enumerate(events):
        ax.plot(0, row, "o", color="navy")
        ax.text(-0.1, row, str(year), ha="right", va="center",
                fontweight="bold", fontsize=fontsize)
        ax.text(0.1, row, textwrap.fill(text, width), ha="left", va="center",
                fontsize=fontsize)
    ax.set_xlim(-1, 4)
    ax.set_ylim(len(events) - 0.5, -0.5)
    ax.axis("off")
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight")
    plt.close(fig)
    display(SVG(buf.getvalue()))
