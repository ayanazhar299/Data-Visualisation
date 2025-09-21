import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def plot_sat_hist(data_path: Path, out_path: Path):
    df = pd.read_csv(data_path)
    plt.figure()
    plt.hist(df["Score"], bins=10)
    plt.title("SAT Scores – Histogram")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    ensure_dir(out_path.parent)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def plot_sat_bar_top(data_path: Path, out_path: Path, top: int = 10):
    df = pd.read_csv(data_path).sort_values("Score", ascending=False).head(top)
    plt.figure()
    plt.bar(df["Name"], df["Score"])
    plt.title(f"Top {top} SAT Scores – Bar Chart")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.xticks(rotation=45, ha="right")
    ensure_dir(out_path.parent)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def plot_cricket_bar(data_path: Path, out_path: Path, metric: str = "Runs", top: int = 8):
    df = pd.read_csv(data_path).sort_values(metric, ascending=False).head(top)
    plt.figure()
    plt.bar(df["Player"], df[metric])
    plt.title(f"Top {top} Players by {metric} – Bar Chart")
    plt.xlabel("Player")
    plt.ylabel(metric)
    plt.xticks(rotation=45, ha="right")
    ensure_dir(out_path.parent)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def plot_cricket_hist(data_path: Path, out_path: Path, metric: str = "Runs"):
    df = pd.read_csv(data_path)
    plt.figure()
    plt.hist(df[metric], bins=8)
    plt.title(f"{metric} Distribution – Histogram")
    plt.xlabel(metric)
    plt.ylabel("Frequency")
    ensure_dir(out_path.parent)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def main():
    parser = argparse.ArgumentParser(description="Data Visualization: SAT & Cricket")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sat = sub.add_parser("sat", help="Work with SAT dataset")
    sat_sub = sat.add_subparsers(dest="chart", required=True)

    sat_hist = sat_sub.add_parser("hist", help="Histogram of SAT scores")
    sat_hist.add_argument("--data", default="data/sat_scores.csv")
    sat_hist.add_argument("--out", default="outputs/sat_hist.png")

    sat_bar = sat_sub.add_parser("bar", help="Bar chart of top SAT scores")
    sat_bar.add_argument("--data", default="data/sat_scores.csv")
    sat_bar.add_argument("--out", default="outputs/sat_top10_bar.png")
    sat_bar.add_argument("--top", type=int, default=10)

    cr = sub.add_parser("cricket", help="Work with cricket dataset")
    cr_sub = cr.add_subparsers(dest="chart", required=True)

    cr_bar = cr_sub.add_parser("bar", help="Bar chart of top players by metric")
    cr_bar.add_argument("--data", default="data/cricket_stats.csv")
    cr_bar.add_argument("--out", default="outputs/cricket_top_runs_bar.png")
    cr_bar.add_argument("--metric", choices=["Runs","Wickets","Matches"], default="Runs")
    cr_bar.add_argument("--top", type=int, default=8)

    cr_hist = cr_sub.add_parser("hist", help="Histogram of metric distribution")
    cr_hist.add_argument("--data", default="data/cricket_stats.csv")
    cr_hist.add_argument("--out", default="outputs/cricket_runs_hist.png")
    cr_hist.add_argument("--metric", choices=["Runs","Wickets","Matches"], default="Runs")

    args = parser.parse_args()
    if args.cmd == "sat":
        if args.chart == "hist":
            plot_sat_hist(Path(args.data), Path(args.out))
        elif args.chart == "bar":
            plot_sat_bar_top(Path(args.data), Path(args.out), top=args.top)
    elif args.cmd == "cricket":
        if args.chart == "bar":
            plot_cricket_bar(Path(args.data), Path(args.out), metric=args.metric, top=args.top)
        elif args.chart == "hist":
            plot_cricket_hist(Path(args.data), Path(args.out), metric=args.metric)

if __name__ == "__main__":
    main()