"""Plot a fitted line. Students supply the coefficients, not predictions."""

import matplotlib.pyplot as plt


def plot_fit(heights, weights, intercept, slope, filename):
    """Save a scatterplot and fitted line; heights in dm and weights in kg."""
    ends = [min(heights), max(heights)]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(heights, weights, alpha=0.6, label="Recorded weight")
    ax.plot(ends, [intercept + slope * h for h in ends],
            color="darkorange", label="Least-squares fit")
    ax.set(xlabel="Height (dm)", ylabel="Weight (kg)",
           title=f"Weight versus height: {len(heights)} Pokémon")
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)
