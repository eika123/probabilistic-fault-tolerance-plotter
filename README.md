# Probabilistic Fault Tolerance Plotter 

Scripts for computing and plotting faulty partition probabilities.

## Files

- `distributions.py` — probability functions (`P_at_least_one_correct`, `P_all_faulty_in_at_least_one_partition`, `P_majority_correct`, `P_majority_faulty_in_at_least_one_partition`).
- `prob-corrupt-partition.py` — generates plots and saves them to `plots/`.
- `calculator.py` — prints probabilities for a single `(f, k, r)` point.
- `clean.py` — deletes generated `.png` files from `plots/` and the repo root.

## Usage

```bash
# Plot all distributions with defaults
uv run python prob-corrupt-partition.py

# Plot one distribution with custom bounds and log y-axis
uv run python prob-corrupt-partition.py -p maj --kmin 2 --kmax 5 --maj-rmin 10 --maj-rmax 20 --maj-rstep 2 --logy

# Show plot selector menu and options
uv run python prob-corrupt-partition.py -h

# Compute probabilities for a single configuration
uv run python calculator.py -f 0.2 -k 4 -r 20

# Remove generated PNG files
uv run python clean.py
```

The script use `argparse`, so you get the helpmessage by passing the `--help` argument.