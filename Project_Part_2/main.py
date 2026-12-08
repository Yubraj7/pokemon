"""Predict a Pokemon's weight (kg) from its height (dm) with least squares."""

import csv
from pathlib import Path
from statistics import median
from timeit import repeat

import numpy as np

from plot_fit import plot_fit

FOLDER = Path(__file__).parent


def fit_line(heights, weights):
    """Return (intercept, slope) of the least-squares line."""
    count = len(heights)

    height_total = 0
    weight_total = 0
    for height, weight in zip(heights, weights):
        height_total += height
        weight_total += weight
    mean_height = height_total / count
    mean_weight = weight_total / count

    top = 0
    bottom = 0
    for height, weight in zip(heights, weights):
        top += (height - mean_height) * (weight - mean_weight)
        bottom += (height - mean_height) ** 2

    slope = top / bottom
    intercept = mean_weight - slope * mean_height
    return intercept, slope


def load_pokemon(path):
    """Return parallel lists of names, heights and weights from the CSV."""
    names, heights, weights = [], [], []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            names.append(row["name"])
            heights.append(float(row["height_dm"]))
            weights.append(float(row["weight_kg"]))
    return names, heights, weights


def run_sample():
    names = ["Pikachu", "Charmander", "Clefairy"]
    heights = [4, 6, 6]
    weights = [6.0, 8.5, 7.5]

    intercept, slope = fit_line(heights, weights)
    print("Three-Pokemon sample")
    print(f"intercept = {intercept:.6f} kg, slope = {slope:.6f} kg/dm")
    for name, height in zip(names, heights):
        print(f"  {name}: fitted {intercept + slope * height:.4f} kg")

    plot_fit(heights, weights, intercept, slope, FOLDER / "sample_fit.png")


def run_full():
    names, heights, weights = load_pokemon(FOLDER / "pokemon.csv")
    print(f"\nFull dataset: {len(names)} Pokemon")

    for label, extreme in [("Minimum", min(weights)), ("Maximum", max(weights))]:
        tied = [n for n, w in zip(names, weights) if w == extreme]
        print(f"{label} weight {extreme} kg: {', '.join(tied)}")

    intercept, slope = fit_line(heights, weights)
    print(f"My function: intercept = {intercept:.6f}, slope = {slope:.6f}")

    A = np.column_stack((np.ones(len(heights)), heights))
    b = np.array(weights)
    solution = np.linalg.lstsq(A, b, rcond=None)[0]
    np_intercept, np_slope = float(solution[0]), float(solution[1])
    print(f"NumPy:       intercept = {np_intercept:.6f}, slope = {np_slope:.6f}")
    same = np.allclose([intercept, slope], solution)
    print(f"Coefficients agree within tolerance: {same}")

    plot_fit(heights, weights, np_intercept, np_slope, FOLDER / "full_fit.png")

    fitted = [np_intercept + np_slope * h for h in heights]
    residuals = [w - f for w, f in zip(weights, fitted)]
    for label, extreme in [
        ("Largest positive", max(residuals)),
        ("Most negative", min(residuals)),
    ]:
        for name, w, f, r in zip(names, weights, fitted, residuals):
            if np.isclose(r, extreme, rtol=0, atol=1e-9):
                print(f"{label} residual: {name}, recorded {w:.1f} kg, "
                      f"fitted {f:.2f} kg, residual {r:+.2f} kg")

    print()
    for label, fit in [
        ("My function", lambda: fit_line(heights, weights)),
        ("NumPy", lambda: np.linalg.lstsq(A, b, rcond=None)),
    ]:
        batches = repeat(fit, number=100, repeat=5)
        print(f"{label}: {1000 * median(batches) / 100:.4f} ms per fit")


if __name__ == "__main__":
    run_sample()
    run_full()
