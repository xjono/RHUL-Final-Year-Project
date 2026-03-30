"""
This script is responsible to plot and outline the results from my four benchmark tests from test_rig.py.

Datasets:
  1. benchmark_results_dataset.csv - 1000 easy online puzzles (baseline)
  2. benchmark_results_random_generated.csv - 750 random puzzles, varying clue density
  3. benchmark_results_unique_generated.csv - 205 unique-solution puzzles = [100 "Easy" - 75 "Medium" - 30 "Hard"]
  4. benchmark_results_16x16_random_generated.csv - 15 large 16x16 puzzles = [5 "Easy" - 5 "Medium" - 5 "Hard"]
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np


# when running the script the benchmark results should be in its same folder
# (for example both the script and the results in the product folder)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# dictionary mapping keys to the csv filenames
FILES = {
    "dataset":   "benchmark_results_dataset.csv",
    "random":    "benchmark_results_random_generated.csv",
    "unique":    "benchmark_results_unique_generated.csv",
    "sixteen":   "benchmark_results_16x16_random_generated.csv",
}

SOLVERS = ["Backtracking", "AC-3", "Z3"]
TIME_COLS = ["Backtracking_Time",         "AC3_Time",         "Z3_Time"]
MEM_COLS = ["Backtracking_Peak_Memory",  "AC3_Peak_Memory",  "Z3_Peak_Memory"]
SOL_COLS = ["Backtracking_Solved",       "AC3_Solved",       "Z3_Solved"]

PALETTE = {"Backtracking": "#4878CF", "AC-3": "#6ACC65", "Z3": "#D65F5F"}

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"font.size": 11})


def load(key):
    """
    Load function to get chosen results file.

    Args:
        key (str): uses a dictionary that maps a key to a filename
    """

    path = os.path.join(SCRIPT_DIR, FILES[key])
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"[WARN] File not found: {path}")
        return None


def save(fig, name):
    """
    Save function to store current plot.

    Args:
        fig (plot): the current plot being saved
        name (str): name of the plot
    """

    out = os.path.join(SCRIPT_DIR, name)
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print(f"  Saved: {name}")
    plt.close(fig)


def plot_baseline(df):
    """
    First plotting function. Uses the baseline results csv file to print useful logs and plot the data gathered. 

    Args:
        df (pd.DataFrame): benchmark data in use.
    """

    print("\n[1] Baseline performance (dataset)...")

    print("  Coverage:")
    for col, label in zip(SOL_COLS, SOLVERS):
        n = (df[col] == True).sum()
        print(f"    {label}: {n}/{len(df)} ({100*n/len(df):.1f}%)")

    print("  Time (s):")
    for col, label in zip(TIME_COLS, SOLVERS):
        print(
            f"    {label}: mean={df[col].mean():.4f}  median={df[col].median():.4f}  var={df[col].var():.6f}")

    print("  Memory (MB):")
    for col, label in zip(MEM_COLS, SOLVERS):
        print(
            f"    {label}: mean={df[col].mean():.4f}  median={df[col].median():.4f}  var={df[col].var():.6f}")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Baseline Performance — Online Dataset (n=1,000)",
                 fontsize=14, fontweight="bold")

    # Plotting time on a boxplot aka Whisker box diagram
    time_df = df[TIME_COLS].copy()
    time_df.columns = SOLVERS
    time_long = time_df.melt(var_name="Solver", value_name="Time (s)")
    sns.boxplot(data=time_long, x="Time (s)", y="Solver", hue="Solver", orient="h",
                palette=PALETTE, legend=False, ax=axes[0])
    axes[0].set_title("Execution Time")
    axes[0].set_xlabel("Time (Seconds)")
    axes[0].set_ylabel("")

    # Same with peak memory data gathered
    mem_df = df[MEM_COLS].copy()
    mem_df.columns = SOLVERS
    mem_long = mem_df.melt(var_name="Solver", value_name="Peak Memory (MB)")
    sns.boxplot(data=mem_long, x="Peak Memory (MB)", y="Solver", hue="Solver", orient="h",
                palette=PALETTE, legend=False, ax=axes[1])
    axes[1].set_title("Peak Memory Usage")
    axes[1].set_xlabel("Peak Memory (MB)")
    axes[1].set_ylabel("")

    plt.tight_layout()
    save(fig, "plot1_baseline_boxplots.png")


def plot_coverage(df, title, filename, note=None):
    """
    Plotting function to create bar chart for solvers coverage (amount of puzzles solved successfully)

    Args:
        df (pd.DataFrame): benchmark data in use.
        title (str): title for the plot
        filename (str): csv file name
        note (str): optional additional note
    """

    print(f"\n[2] Coverage chart — {title}...")

    totals, solved_counts = [], []
    for col in SOL_COLS:
        n = (df[col] == True).sum()
        solved_counts.append(n)
        totals.append(len(df))
        pct = 100 * n / len(df)
        print(f"  {col}: {n}/{len(df)} ({pct:.1f}%)")

    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(SOLVERS))
    width = 0.4

    solved_pcts = [100 * s / t for s, t in zip(solved_counts, totals)]
    unsolved_pcts = [100 - p for p in solved_pcts]

    bars_s = ax.bar(x, solved_pcts,   width, label="Solved",
                    color=[PALETTE[s] for s in SOLVERS], alpha=0.85)
    bars_u = ax.bar(x, unsolved_pcts, width, bottom=solved_pcts,
                    label="Unsolved", color=[PALETTE[s] for s in SOLVERS], alpha=0.25, hatch="//")

    # Label each bar with count and %
    for bar, s, t in zip(bars_s, solved_counts, totals):
        pct = 100 * s / t
        ax.text(bar.get_x() + bar.get_width() / 2, pct / 2,
                f"{s}/{t}\n({pct:.0f}%)", ha="center", va="center",
                fontsize=10, fontweight="bold", color="white")

    ax.set_xticks(x)
    ax.set_xticklabels(SOLVERS, fontsize=12)
    ax.set_ylabel("Percentage of Puzzles (%)")
    ax.set_ylim(0, 115)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.legend(loc="upper right")

    if note:
        ax.text(0.5, -0.13, note, transform=ax.transAxes, ha="center",
                fontsize=9, style="italic", color="gray")

    plt.tight_layout()
    save(fig, filename)


def plot_clue_density(df):
    """
    Plotting function that looks at how the solvers adapt to the puzzles clue density.

    Args:
        df (pd.DataFrame): benchmark data in use.
    """

    print("\n[3] Time vs clue density (random)...")

    clue_start = 45
    df = df.copy()
    # step of -2 between each clue density
    df["Clues"] = clue_start - (df["Puzzle_ID"] // 50) * 2

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle("Solver Performance vs Clue Density — Random Generated (n=750)",
                 fontsize=14, fontweight="bold")

    clue_values = sorted(df["Clues"].unique())

    for solver, time_col, sol_col in zip(SOLVERS, TIME_COLS, SOL_COLS):
        # Only including rows where the solver actually solved the puzzle
        df_solved = df[df[sol_col] == True]
        medians = df_solved.groupby("Clues")[time_col].median()
        p25 = df_solved.groupby("Clues")[time_col].quantile(0.25)
        p75 = df_solved.groupby("Clues")[time_col].quantile(0.75)

        clues_present = medians.index.tolist()
        axes[0].plot(clues_present, medians.values, marker="o", label=solver,
                     color=PALETTE[solver], linewidth=2)
        axes[0].fill_between(clues_present, p25.values, p75.values,
                             alpha=0.15, color=PALETTE[solver])

    # setting the x-axis with easier to harder puzzles (more to less clues) from left to right
    axes[0].invert_xaxis()
    axes[0].set_xlabel("Number of Clues (fewer = harder →)")
    axes[0].set_ylabel("Median Solve Time (s)")
    axes[0].set_title("Median Solve Time (solved puzzles only)")
    axes[0].legend()

    # Log scale version — makes backtracking's spikes visible without disrupting the AC3/Z3 plots
    for solver, time_col, sol_col in zip(SOLVERS, TIME_COLS, SOL_COLS):
        df_solved = df[df[sol_col] == True]
        medians = df_solved.groupby("Clues")[time_col].median()
        axes[1].plot(medians.index.tolist(), medians.values, marker="o",
                     label=solver, color=PALETTE[solver], linewidth=2)

    axes[1].invert_xaxis()
    axes[1].set_yscale("log")
    axes[1].set_xlabel("Number of Clues (fewer = harder →)")
    axes[1].set_ylabel("Median Solve Time (s, log scale)")
    axes[1].set_title("Median Solve Time — Log Scale")
    axes[1].legend()

    # Annotating AC-3 solve rate per clue density on the left plot
    for clue in clue_values:
        subset = df[df["Clues"] == clue]
        ac3_rate = (subset["AC3_Solved"] == True).mean()
        if ac3_rate < 1.0:  # This is a check for AC-3, did it solve all the puzzles at this density or not?
            # Find y position (AC-3 median at this clue level, or top of axis)
            subset_solved = subset[subset["AC3_Solved"] == True]
            if not subset_solved.empty:
                y = subset_solved["AC3_Time"].median()
                # adds the percentage of puzzles it solved
                axes[0].annotate(f"{ac3_rate:.0%}", (clue, y),
                                 textcoords="offset points", xytext=(0, 8),
                                 ha="center", fontsize=7, color=PALETTE["AC-3"])

    plt.tight_layout()
    save(fig, "plot3_clue_density.png")


def plot_unique(df):
    """
    Plotting function specifically for the unique sudoku puzzles.
    Note: using log-scale to make boxes visible from backtracking outliers, still allows us to see the general trend.

    Args:
        df (pd.DataFrame): benchmark data in use.
    """
    print("\n[4] Unique puzzles — time and memory...")

    print("  Time (s):")
    for col, label in zip(TIME_COLS, SOLVERS):
        print(
            f"    {label}: mean={df[col].mean():.4f}  median={df[col].median():.4f}  var={df[col].var():.6f}")
    print("  Memory (MB):")
    for col, label in zip(MEM_COLS, SOLVERS):
        print(
            f"    {label}: mean={df[col].mean():.4f}  median={df[col].median():.4f}  var={df[col].var():.6f}")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Unique-Solution Puzzles — Time & Memory (n=204)\n",
                 fontsize=13, fontweight="bold")

    time_df = df[TIME_COLS].copy()
    time_df.columns = SOLVERS
    time_long = time_df.melt(var_name="Solver", value_name="Time (s)")
    sns.boxplot(data=time_long, x="Time (s)", y="Solver", hue="Solver", orient="h",
                palette=PALETTE, legend=False, ax=axes[0])
    axes[0].set_xscale("log")
    axes[0].set_title("Execution Time (log scale)")
    axes[0].set_xlabel("Time (Seconds, log scale)")
    axes[0].set_ylabel("")
    axes[0].text(0.98, 0.04,
                 "Backtracking outlier ~330s\n(hard unique puzzle)",
                 transform=axes[0].transAxes, ha="right", va="bottom",
                 fontsize=8, color="gray", style="italic")

    mem_df = df[MEM_COLS].copy()
    mem_df.columns = SOLVERS
    mem_long = mem_df.melt(var_name="Solver", value_name="Peak Memory (MB)")
    sns.boxplot(data=mem_long, x="Peak Memory (MB)", y="Solver", hue="Solver", orient="h",
                palette=PALETTE, legend=False, ax=axes[1])
    axes[1].set_title("Peak Memory Usage")
    axes[1].set_xlabel("Peak Memory (MB)")
    axes[1].set_ylabel("")

    plt.tight_layout()
    save(fig, "plot4_unique_boxplots.png")


def plot_16x16(df):
    """
    Plotting function to display how the solvers react to the 16x16 puzzles.

    Args:
        df (pd.DataFrame): benchmark data in use.
    """
    print("\n[5] 16x16 puzzles...")

    # Replace "timeout" strings in Solved cols with boolean
    for col in SOL_COLS:
        df[col] = df[col].apply(lambda x: False if str(
            x).lower() == "timeout" else x)
        df[col] = df[col].astype(bool)

    # Cap timeout times (120s) for display — mark them
    df = df.copy()
    for col in TIME_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    difficulties = df["Difficulty"].unique()
    print(f"  Difficulties: {difficulties.tolist()}")

    for diff in difficulties:
        sub = df[df["Difficulty"] == diff]
        print(f"\n  {diff} (n={len(sub)}):")
        for col, label in zip(SOL_COLS, SOLVERS):
            n = sub[col].sum()
            print(f"    {label} solved: {n}/{len(sub)}")
        for col, label in zip(TIME_COLS, SOLVERS):
            print(
                f"    {label}: mean={sub[col].mean():.2f}s  max={sub[col].max():.2f}s")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("16×16 Sudoku — Solver Performance by Difficulty (n=15)",
                 fontsize=14, fontweight="bold")

    diff_order = ["Easy", "Medium", "Hard"]
    x = np.arange(len(diff_order))
    width = 0.25
    offsets = [-width, 0, width]

    for ax_idx, (cols, ylabel) in enumerate([(TIME_COLS, "Time (Seconds)"), (MEM_COLS, "Peak Memory (MB)")]):
        ax = axes[ax_idx]
        for i, (solver, col) in enumerate(zip(SOLVERS, cols)):
            means, stds, xs_points, ys_points = [], [], [], []
            for j, diff in enumerate(diff_order):
                sub = df[df["Difficulty"] == diff][col]
                means.append(sub.mean())
                stds.append(sub.std())
                for val in sub:
                    xs_points.append(j + offsets[i])
                    ys_points.append(val)

            bars = ax.bar(x + offsets[i], means, width, label=solver,
                          color=PALETTE[solver], alpha=0.8, yerr=stds,
                          error_kw={"elinewidth": 1.2, "capsize": 3})

            # Overlay individual data points
            ax.scatter(xs_points, ys_points, color=PALETTE[solver],
                       s=20, zorder=5, alpha=0.7, edgecolors="white", linewidths=0.5)

        ax.set_xticks(x)
        ax.set_xticklabels(diff_order, fontsize=12)
        ax.set_ylabel(ylabel)
        ax.set_title("Execution Time" if ax_idx == 0 else "Peak Memory Usage")
        ax.legend()

        # Annotate timeout bar for backtracking on Hard
        if ax_idx == 0:
            hard_idx = diff_order.index("Hard")
            bt_offset = offsets[0]
            ax.annotate("[timeout]\n(120s cap)", xy=(hard_idx + bt_offset, 120),
                        xytext=(hard_idx + bt_offset - 0.35, 100),
                        arrowprops=dict(arrowstyle="->", color="gray"),
                        fontsize=8, color="gray")

    plt.tight_layout()
    save(fig, "plot5_16x16_bars.png")


if __name__ == "__main__":
    print("Sudoku Solver Benchmark Analysis")

    df_base = load("dataset")
    df_rand = load("random")
    df_uniq = load("unique")
    df_16 = load("sixteen")

    # if any of the results data is missing, this will not interrupt the script.
    if df_base is not None:
        plot_baseline(df_base)
    if df_rand is not None:
        plot_coverage(
            df_rand,
            title="Solver Coverage — Random Generated Puzzles (n=750)",
            filename="plot2_random_coverage.png",
            note="AC-3 fails on most puzzles because the constraint propagation alone is "
            "insufficient without a search component for harder clue densities.")
    if df_rand is not None:
        plot_clue_density(df_rand)
    if df_uniq is not None:
        plot_coverage(
            df_uniq,
            title="Solver Coverage — Unique-Solution Puzzles (n=204)",
            filename="plot2b_unique_coverage.png",
            note="Coverage comparison is indicative only — uniqueness was verified "
                 "via backtracking, which may bias puzzle difficulty toward backtracking.")
        plot_unique(df_uniq)
    if df_16 is not None:
        plot_16x16(df_16)

    print("\nDone. All plots saved.")
