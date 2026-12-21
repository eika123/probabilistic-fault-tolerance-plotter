import math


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


