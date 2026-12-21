import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Same input -> byte-identical SVG, so rebuilding does not show up as a git change.
matplotlib.rcParams["svg.hashsalt"] = "timeline"
# DejaVu Sans ships with matplotlib, so every machine draws the same timeline.
matplotlib.rcParams["font.family"] = "DejaVu Sans"

# The SVG is drawn exactly as wide as the website's text column (750 px =
# 562.5 pt) and the page shows it at 100% width. So on the website it is never
# scaled, and 11.5 pt DejaVu Sans has the same x-height as the 16 px body text.
# In the PDF, 100% width shrinks it to the text width, which brings the text
# down to about the body-text size there too.
COLUMN_WIDTH_IN = 562.5 / 72
TEXT_COLOR = "#44403c"   # the website's body-text gray


def timeline(events, filename, width=70, fontsize=11.5):
    """Draw a vertical timeline of (year, description) pairs and save it as an SVG.

    Show it with a {figure} directive that names the same file and has
    `:width: 100%`.
    """
    line_h = fontsize * 1.25 / 72          # inches per text line
    gap = fontsize * 0.9 / 72              # inches between events
    wrapped = [textwrap.fill(text, width) for _, text in events]
    heights = [max(1, w.count("\n") + 1) * line_h for w in wrapped]
    total = sum(heights) + gap * (len(events) + 1)

    fig = plt.figure(figsize=(COLUMN_WIDTH_IN, total))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, COLUMN_WIDTH_IN)
    ax.set_ylim(total, 0)
    ax.axis("off")

    x_line = 0.75
    ax.plot([x_line, x_line], [0, total], color="#9ca3af", lw=1.5)
    y = gap
    for (year, _), text, h in zip(events, wrapped, heights):
        mid = y + h / 2
        ax.plot(x_line, mid, "o", color="navy", ms=6)
        ax.text(x_line - 0.12, mid, str(year), ha="right", va="center",
                fontweight="bold", fontsize=fontsize, color=TEXT_COLOR)
        ax.text(x_line + 0.15, mid, text, ha="left", va="center",
                fontsize=fontsize, color=TEXT_COLOR, linespacing=1.25)
        y += h + gap
    fig.savefig(filename, format="svg", metadata={"Date": None})
    plt.close(fig)
