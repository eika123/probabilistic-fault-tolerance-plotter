import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use("TkAgg")  # eller "TkAgg"
plt.style.use("ggplot")


def P_at_least_one_correct(f:float, k:float, r:float) -> float:
    r"""P(at least one correct per partition) = $(1 - f^r)^k$"""
    return (1 - f**r) ** k

def P_all_faulty_in_at_least_one_partition(f: float, k:float, r:float) -> float:
    r"""P(all faulty in at least one partition)"""
    return 1 - P_at_least_one_correct(f, k, r)

def P_majority_correct(f:float, k:float, r:float) -> float:
    r"""P(majority correct per partition) = $P(\mathrm{Bin}(r, f) < r/2)^k$"""
    max_faulty = (r - 1) // 2
    p_partition = sum(
        math.comb(r, i) * (f**i) * ((1 - f) ** (r - i))
        for i in range(max_faulty + 1)
    )
    return p_partition**k

def P_majority_faulty_in_at_least_one_partition(f: float, k:float, r:float) -> float:
    r"""1 - P(majority correct per partition) = $1 - P(\mathrm{Bin}(r, f)$"""
    return 1 - P_majority_correct(f, k, r)

# Parameters
f = 0.2 # probability of a randomly selected node being faulty
k = 4   # number of partitions
r = 20   # number of replicas per partition


print(f"r={r} replicas in each partition, with k={k} partitions total.")
print(f"P(all faulty nodes in a given partition) = f**r = {f**r}")
print(f"P(at least one correct replica in a given partition) = (1 - f**r) = {(1 - f**r)}")
print("   P(at least one correct replica in each partition)")
print(" = (1 - f**r)**k")
print(f" = {(1 - f**r)**k}")
print()
print(f"{P_majority_correct.__doc__} = {P_majority_correct(f, k, r)}")


def plot(prob: callable[[float, float, float], float], kmin:int, kmax: int, rmin:int, rmax: int, rstep=1, logy: bool = False):
    f_vals = np.linspace(0.01, 0.3, 300)
    k_vals = np.arange(kmin, kmax + 1)
    r_vals = np.arange(rmin, rmax + 1, rstep)

    n = len(k_vals)
    ncols = math.ceil(math.sqrt(n))
    nrows = math.ceil(n / ncols)

    fig, axes = plt.subplots(
        nrows, ncols, figsize=(5 * ncols, 3.5 * nrows), sharex=True, sharey=True, squeeze=False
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
    suffix = "_log" if logy else ""
    fig.savefig(f"{prob.__name__}{suffix}.png", dpi=150)
    plt.show()

plot(P_at_least_one_correct, kmin=2, kmax=5, rmin=2, rmax=7)
plot(P_all_faulty_in_at_least_one_partition, kmin=2, kmax=5, rmin=2, rmax=7)
plot(P_majority_correct, kmin=2, kmax=5, rmin=10, rmax=20, rstep=2)
plot(P_majority_faulty_in_at_least_one_partition, kmin=2, kmax=5, rmin=10, rmax=20, rstep=2)