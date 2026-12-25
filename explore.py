"""Independent plotting companion. Supply a CSV or use the teaching example."""
import argparse
import csv
import math
from datetime import date
from statistics import correlation, linear_regression

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def read_rows(path):
    if not path:
        # Two rising groups with a falling pooled trend. No real observations.
        return [(date(2021 + g, i + 1, 1), 12 + 44*g + i*4,
                 9 - 6*g + i*0.4 + (i % 2)*0.6)
                for g in range(2) for i in range(6)]
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = []
        for n, row in enumerate(csv.DictReader(stream), 2):
            day = date.fromisoformat(row["date"])
            x, y = float(row["coverage_pct"]), float(row["death_rate"])
            if not 0 <= x <= 100 or not math.isfinite(y) or y < 0:
                raise ValueError(f"Invalid coverage or death rate on row {n}")
            rows.append((day, x, y))
    return sorted(rows)


def plot(rows, units, output, demo):
    if len(rows) < 3 or any(len(set(col)) < 2 for col in list(zip(*rows))[1:]):
        raise ValueError("Need three complete rows with variation in both measures.")
    dates, x, y = zip(*rows)
    years = sorted({d.year for d in dates})
    slope, intercept = linear_regression(x, y)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
    fig.suptitle("Teaching example / synthetic data only" if demo else
                 f"Supplied data / {len(rows)} observations", fontsize=18)
    cover, deaths, scatter, spread = axes.flat
    for ax, values, label, color in [(cover, x, "Vaccination coverage (%)", "#23579d"),
                                     (deaths, y, units, "#a33c23")]:
        ax.plot(dates, values, ".-", color=color)
        ax.set_title(label)
        ax.tick_params(axis="x", rotation=25)
        ax.xaxis.set_major_locator(matplotlib.dates.AutoDateLocator(maxticks=6))
    samples = []
    print(f"Pooled n={len(x)}, r={correlation(x,y):.4f}")
    for year in years:
        xs, ys = zip(*[(a,b) for d,a,b in rows if d.year == year])
        samples.append(ys)
        scatter.scatter(xs, ys, alpha=.65, label=str(year))
        if len(xs) >= 3 and min(xs) != max(xs) and min(ys) != max(ys):
            print(f"{year} n={len(xs)}, r={correlation(xs,ys):.4f}")
    ends = [min(x), max(x)]
    scatter.plot(ends, [intercept + slope*z for z in ends], color="#172b44")
    scatter.legend()
    scatter.set(title=f"Pooled fit / r = {correlation(x,y):.2f}",
                xlabel="Coverage (%)", ylabel=units)
    spread.boxplot(samples)
    spread.set_xticks(range(1, len(years)+1), years)
    spread.set(title="Distribution by year", ylabel=units)
    for ax in axes.flat:
        ax.spines[["right","top"]].set_visible(False)
        ax.grid(axis="y", alpha=.2)
    fig.savefig(output, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?")
    parser.add_argument("--units", help="Death-rate denominator and time window")
    parser.add_argument("--output", default="analysis.png")
    args = parser.parse_args()
    if args.csv and not args.units:
        parser.error("Provide --units for your supplied death rates.")
    plot(read_rows(args.csv), args.units or "Example rate (arbitrary units)",
         args.output, not args.csv)
