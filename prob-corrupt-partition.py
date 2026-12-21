import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use("TkAgg")  # eller "TkAgg"


def P_at_least_one_honest(f:float, k:float, r:float) -> float:
    """P(at least one honest per partition) = (1 - f^r)^k"""
    return (1 - f**r) ** k

def P_majority_honest(f:float, k:float, r:float) -> float:
    """P(majority honest per partition) = P(Bin(r, f) < r/2)^k"""
    max_faulty = (r - 1) // 2
    p_partition = sum(
        math.comb(r, i) * (f**i) * ((1 - f) ** (r - i))
        for i in range(max_faulty + 1)
    )
    return p_partition**k


# Parameters
f = 0.2 # byzantine probability
k = 4   # number of partitions
r = 24   # number of replicas per partition


print(f"r={r} replicas in each partition, with k={k} partitions total.")
print(f"P(all faulty nodes in a given partition) = f**r = {f**r}")
print(f"P(at least one correct replica in a given partition) = (1 - f**r) = {(1 - f**r)}")
print("   P(at least one correct replica in each partition)")
print(" = (1 - f**r)**k")
print(f" = {(1 - f**r)**k}")
print()
print(f"{P_majority_honest.__doc__} = {P_majority_honest(f, k, r)}")


def plot(prob: callable[[float, float, float], float], kmax: int, rmax: int):
    f_vals = np.linspace(0.01, 0.3, 300)
    k_vals = np.arange(2, kmax + 1)
    r_vals = np.arange(4, rmax + 1)

    n = len(k_vals)
    ncols = math.ceil(math.sqrt(n))
    nrows = math.ceil(n / ncols)

    fig, axes = plt.subplots(
        nrows, ncols, figsize=(5 * ncols, 3.5 * nrows), sharex=True, sharey=True, squeeze=False
    )

    for ax, k_val in zip(axes.flat, k_vals):
        for r_val in r_vals:
            ax.plot(f_vals, prob(f_vals, k_val, r_val), label=f"r = {r_val}")
        ax.set_title(f"k = {k_val} partitions")
        ax.grid(True, alpha=0.3)
        ax.legend()

    for ax in axes.flat[n:]:
        ax.set_visible(False)

    for col in range(ncols):
        # Label the lowest visible subplot in each column
        row = nrows - 1 if (nrows - 1) * ncols + col < n else nrows - 2
        if row >= 0:
            axes[row, col].set_xlabel("Byzantine probability (f)")
            axes[row, col].tick_params(labelbottom=True)

    title = (prob.__doc__ or prob.__name__.replace("_", " ")).strip()

    for ax in axes[:, 0]:
        ax.set_ylabel("Probability")

    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(f"{prob.__name__}.png", dpi=150)
    plt.show()

plot(P_at_least_one_honest, kmax=5, rmax=7)
plot(P_majority_honest, kmax=5, rmax=13)