import argparse

from distributions import P_majority_correct

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compute and plot Byzantine partition corruption probabilities."
    )
    parser.add_argument(
        "-f",
        type=float,
        default=0.2,
        help="Probability of a randomly selected node being faulty (default: %(default)s)",
    )
    parser.add_argument(
        "-k", type=int, default=4, help="Number of partitions (default: %(default)s)"
    )
    parser.add_argument(
        "-r",
        type=int,
        default=20,
        help="Number of replicas per partition (default: %(default)s)",
    )
    args = parser.parse_args()

    # Parameters
    f = args.f
    k = args.k
    r = args.r

    print(f"r={r} replicas in each partition, with k={k} partitions total.")
    print(f"P(all faulty nodes in a given partition) = f**r = {f**r}")
    print(
        f"P(at least one correct replica in a given partition) = (1 - f**r) = {(1 - f**r)}"
    )
    print("   P(at least one correct replica in each partition)")
    print(" = (1 - f**r)**k")
    print(f" = {(1 - f**r) ** k}")
    print()
    print(f"{P_majority_correct.__doc__} = {P_majority_correct(f, k, r)}")
