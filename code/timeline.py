import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge

# Same input -> byte-identical SVG, so rebuilding does not show up as a git change.
matplotlib.rcParams["svg.hashsalt"] = "timeline"
# DejaVu Sans ships with matplotlib, so every machine draws the same timeline.
matplotlib.rcParams["font.family"] = "DejaVu Sans"

# The SVG is drawn exactly as wide as the website's text column (750 px =
# 562.5 pt) and the page shows it at 100% width. So on the website it is never
# scaled, and 11.5 pt DejaVu Sans has the same x-height as the 16 px body text.
# In the PDF, 100% width shrinks it to the text width.
COLUMN_WIDTH_IN = 562.5 / 72
TEXT_COLOR = "black"

# Colors given to families in the order they first appear.
FAMILY_COLORS = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#8c564b"]


def _as_list(family):
    """Return an event's family, list of families, or None as a list."""
    if family is None:
        return []
    return [family] if isinstance(family, str) else list(family)


def timeline(events, filename, width=72, fontsize=11.5, colors=None):
    """Draw a vertical timeline and save it as an SVG.

    `events` is a list of (year, description, family) tuples. Each family gets
    its own color for its dots and card edges, with a key at the top. The
    family can be left out, as (year, description), for a single-color timeline.
    An event shared by several families takes a list, e.g. ["Bleeke", "Weiland"],
    and its dot and card edge are split between their colors.
    `colors` can map a family name to a color, e.g. {"Bleeke": "blue"}.

    Show the SVG with a {figure} directive that names the same file and has
    `:width: 100%`.
    """
    events = [(e[0], e[1], _as_list(e[2] if len(e) > 2 else None)) for e in events]
    families = []
    for _, _, fams in events:
        for fam in fams:
            if fam not in families:
                families.append(fam)
    palette = dict(zip(families, FAMILY_COLORS))
    palette.update(colors or {})

    line_h = fontsize * 1.25 / 72          # inches per text line
    pad = fontsize * 0.55 / 72             # padding inside a card
    gap = fontsize * 0.75 / 72             # space between cards
    key_h = fontsize * 2.8 / 72 if families else 0
    wrapped = [textwrap.fill(text, width) for _, text, _ in events]
    card_h = [(w.count("\n") + 1) * line_h + 2 * pad for w in wrapped]
    total = key_h + sum(card_h) + gap * (len(events) + 1)

    fig = plt.figure(figsize=(COLUMN_WIDTH_IN, total))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, COLUMN_WIDTH_IN)
    ax.set_ylim(total, 0)
    ax.axis("off")

    # Key
    kx = 0.3
    for fam in families:
        ax.plot(kx, key_h / 2, "o", color=palette[fam], ms=8)
        label = f"{fam} family"
        ax.text(kx + 0.15, key_h / 2, label, va="center",
                fontsize=fontsize, color=TEXT_COLOR)
        kx += 0.45 + len(label) * fontsize * 0.6 / 72

    x_line = 0.75
    card_x = x_line + 0.25
    card_w = COLUMN_WIDTH_IN - card_x - 0.05
    ax.plot([x_line, x_line], [key_h, total], color="#cbd5e1", lw=2)
    y = key_h + gap
    for (year, _, fams), text, h in zip(events, wrapped, card_h):
        event_colors = [palette[fam] for fam in fams] or ["navy"]
        n = len(event_colors)
        mid = y + h / 2
        ax.add_patch(FancyBboxPatch((card_x, y), card_w, h,
                     boxstyle="round,pad=0,rounding_size=0.07",
                     fc="#f3f4f6", ec="#d1d5db", lw=0.8))
        for i, color in enumerate(event_colors):
            ax.add_patch(FancyBboxPatch((card_x, y + h * i / n), 0.05, h * (n - i) / n,
                         boxstyle="round,pad=0,rounding_size=0.025",
                         fc=color, ec="none"))
        ax.plot([x_line, card_x], [mid, mid], color="#cbd5e1", lw=1)
        if n == 1:
            ax.plot(x_line, mid, "o", color=event_colors[0], ms=8)
        else:
            # The y axis points down, so 180 to 360 degrees is the top half.
            for i, color in enumerate(event_colors):
                ax.add_patch(Wedge((x_line, mid), 4.5 / 72, 180 + 360 * i / n,
                             180 + 360 * (i + 1) / n, fc=color, ec="none", zorder=3))
        ax.text(x_line - 0.14, mid, str(year), ha="right", va="center",
                fontweight="bold", fontsize=fontsize, color=TEXT_COLOR)
        ax.text(card_x + 0.15, mid, text, ha="left", va="center",
                fontsize=fontsize, color=TEXT_COLOR, linespacing=1.25)
        y += h + gap
    fig.savefig(filename, format="svg", metadata={"Date": None})
    plt.close(fig)
