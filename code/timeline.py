import matplotlib.pyplot as plt


def timeline(events):
    """Draw a vertical timeline from a list of (year, description) pairs."""
    fig, ax = plt.subplots(figsize=(4, 0.6 * len(events) + 1))
    ax.axvline(0, color="gray")
    for year, text in events:
        ax.plot(0, year, "o", color="navy")
        ax.text(-0.1, year, str(year), ha="right", va="center", fontweight="bold")
        ax.text(0.1, year, text, ha="left", va="center")
    ax.set_xlim(-1, 2)
    ax.invert_yaxis()
    ax.axis("off")
    plt.show()
