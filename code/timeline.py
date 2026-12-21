import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Same input -> byte-identical SVG, so rebuilding does not show up as a git change.
matplotlib.rcParams["svg.hashsalt"] = "timeline"
# DejaVu Sans ships with matplotlib, so every machine draws the same timeline.
matplotlib.rcParams["font.family"] = "DejaVu Sans"


def timeline(events, filename, width=45, fontsize=10):
    """Draw a vertical timeline of (year, description) pairs.

    Saves it as an SVG file next to the Markdown page. Show it on the page with
    a {figure} directive that names the same file, with no :width: option, so
    it is shown at its natural size and the text stays near body-text size on
    the website and in the PDF.
    """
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
    fig.savefig(filename, format="svg", bbox_inches="tight",
                metadata={"Date": None})
    plt.close(fig)
