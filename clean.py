from pathlib import Path


def clean_plots() -> None:
    targets = list(Path(".").glob("*.png"))
    plots_dir = Path("plots")
    if plots_dir.is_dir():
        targets.extend(plots_dir.glob("*.png"))

    for path in targets:
        path.unlink()
        print(f"Removed {path}")

    print(f"Done. Removed {len(targets)} plot(s).")


if __name__ == "__main__":
    clean_plots()
