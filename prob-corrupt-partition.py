import argparse
import math
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use("TkAgg")  # eller "TkAgg"
plt.style.use("ggplot")

from distributions import (
    P_all_faulty_in_at_least_one_partition,
    P_at_least_one_correct,
    P_majority_correct,
    P_majority_faulty_in_at_least_one_partition,
)


def plot(
    prob: callable[[float, float, float], float],
    kmin: int,
    kmax: int,
    rmin: int,
    rmax: int,
    rstep=1,
    logy: bool = False,
):
    f_vals = np.linspace(0.01, 0.3, 300)
    k_vals = np.arange(kmin, kmax + 1)
    r_vals = np.arange(rmin, rmax + 1, rstep)

    n = len(k_vals)
    ncols = math.ceil(math.sqrt(n))
    nrows = math.ceil(n / ncols)

    fig, axes = plt.subplots(
        nrows,
        ncols,
        figsize=(5 * ncols, 3.5 * nrows),
        sharex=True,
        sharey=True,
        squeeze=False,
    )

    for ax, k_val in zip(axes.flat, k_vals):
        for r_val in r_vals:
            ax.plot(f_vals, prob(f_vals, k_val, r_val), label=rf"$r = {r_val}$")
        ax.set_title(rf"$k = {k_val}$ partitions")
        ax.legend()

    for ax in axes.flat[n:]:
        ax.set_visible(False)

    for col in range(ncols):
        # Label the lowest visible subplot in each column
        row = nrows - 1 if (nrows - 1) * ncols + col < n else nrows - 2
        if row >= 0:
            axes[row, col].set_xlabel(r"Byzantine probability ($f$)")
            axes[row, col].tick_params(labelbottom=True)

    title = (prob.__doc__ or prob.__name__.replace("_", " ")).strip()

    if logy:
        axes[0, 0].set_yscale("log")

    for ax in axes[:, 0]:
        ax.set_ylabel("Probability")

    fig.suptitle(title)
    fig.tight_layout()
    plots_dir = Path("plots")
    plots_dir.mkdir(exist_ok=True)
    suffix = "_log" if logy else ""
    fig.savefig(plots_dir / f"{prob.__name__}{suffix}.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    plots = {
        "one": (P_at_least_one_correct, "rmin", "rmax", None),
        "af": (P_all_faulty_in_at_least_one_partition, "rmin", "rmax", None),
        "maj": (P_majority_correct, "maj_rmin", "maj_rmax", "maj_rstep"),
        "mf": (P_majority_faulty_in_at_least_one_partition, "maj_rmin", "maj_rmax", "maj_rstep"),
    }

    parser = argparse.ArgumentParser(
        description="Plot faulty partition probabilities.",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument(
        "-p",
        "--plot",
        choices=["all", *plots.keys()],
        default="all",
        help=(
            "Which plot to generate (default: %(default)s):\n"
            "  all  - all four plots\n"
            "  one  - P(at least one correct per partition)\n"
            "  af   - P(all faulty in at least one partition)\n"
            "  maj  - P(majority correct per partition)\n"
            "  mf   - P(majority faulty in at least one partition)"
        ),
    )
    parser.add_argument("--kmin", type=int, default=2, help="Minimum partitions k (default: %(default)s)")
    parser.add_argument("--kmax", type=int, default=5, help="Maximum partitions k (default: %(default)s)")
    parser.add_argument("--rmin", type=int, default=2, help="Minimum replicas r for all-faulty plots (default: %(default)s)")
    parser.add_argument("--rmax", type=int, default=7, help="Maximum replicas r for all-faulty plots (default: %(default)s)")
    parser.add_argument("--maj-rmin", type=int, default=10, help="Minimum replicas r for majority plots (default: %(default)s)")
    parser.add_argument("--maj-rmax", type=int, default=20, help="Maximum replicas r for majority plots (default: %(default)s)")
    parser.add_argument("--maj-rstep", type=int, default=2, help="Step size for r in majority plots (default: %(default)s)")
    parser.add_argument("--logy", action="store_true", help="Use logarithmic y-axis")
    args = parser.parse_args()

    selected = list(plots.keys()) if args.plot == "all" else [args.plot]
    for key in selected:
        fn, rmin_attr, rmax_attr, rstep_attr = plots[key]
        rstep = getattr(args, rstep_attr) if rstep_attr else 1
        plot(
            fn,
            kmin=args.kmin,
            kmax=args.kmax,
            rmin=getattr(args, rmin_attr),
            rmax=getattr(args, rmax_attr),
            rstep=rstep,
            logy=args.logy,
        )
