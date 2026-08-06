#!/usr/bin/env python3

import sys
import importlib

try:
    import pandas as pd
    _PANDAS_CHECK = True
except ImportError:
    _PANDAS_CHECK = False

try:
    import numpy as np
    _NUMPY_CHECK = True
except ImportError:
    _NUMPY_CHECK = False

try:
    import matplotlib.pyplot as plt
    _MATPLOTLIB_CHECK = True
except ImportError:
    _MATPLOTLIB_CHECK = False


REQUIRED: list[tuple[str, bool, str]] = [
    ('pandas', _PANDAS_CHECK, 'Data manipulation ready'),
    ('numpy', _NUMPY_CHECK, 'Numerical computation ready'),
    ('matplotlib', _MATPLOTLIB_CHECK, 'Visualization ready'),
]


def get_version(package: str) -> str:
    try:
        mod = importlib.import_module(package)
        return str(getattr(mod, '__version__', 'unknown'))
    except ImportError:
        return ''


def check_dependencies() -> bool:
    print("Checking dependencies:")
    all_ok = True
    for pkg, available, desc in REQUIRED:
        if available:
            version = get_version(pkg)
            print(f"[OK] {pkg} ({version}) - {desc}")
        else:
            print(f"[MISSING] {pkg} - {desc.replace('ready', 'required')}")
            all_ok = False
    return all_ok


def show_install_instructions() -> None:
    print("\nTo install all dependencies:")
    print("  pip: pip install -r requirements.txt")
    print("  Poetry: poetry install")


def show_pip_vs_poetry() -> None:
    print("\n=======================================")
    print("   Difference between pip and poetry   ")
    print("=======================================")
    print("\npip:")
    print("  Installation:")
    print("    python3 -m venv venv")
    print("    source venv/bin/activate")
    print("  After installation:")
    print("    pip install -r requirements.txt")
    print("    python3 loading.py")
    print("  Pros: Simple, built into Python, universal")
    print("  Cons: No lock file by default, manually "
          "create virtual environment")
    print()
    print("Poetry:")
    print("  Installation:\n    poetry install")
    print("    If poetry not installed run: pip install poetry")
    print("  After installation:")
    print("    poetry run python3 loading.py ")
    print("  Pros: Auto venv, poetry.lock")
    print("  Cons: Extra tool required")
    print("")


def run_analysis() -> None:
    print("Analyzing matrix data...")

    days = np.arange(1, 29)

    oestrogene = (
        np.sin((days - 5) * np.pi / 14) * 50 + 60
        + np.random.normal(0, 3, 28)
    )
    progesterone = (
        np.maximum(0, np.sin((days - 14) * np.pi / 14)) * 80
        + np.random.normal(0, 3, 28)
    )
    ocytocine = (
        20 + np.random.normal(0, 5, 28)
        + np.where(days == 14, 30, 0)
    )

    df = pd.DataFrame({
        'day': days,
        'oestrogene': oestrogene,
        'progesterone': progesterone,
        'ocytocine': ocytocine,
    })

    print("Analazing data...")
    print("Generating visualization...")
    _, ax = plt.subplots(figsize=(9, 8))

    ax.plot(df['day'], df['oestrogene'],
            label='oestrogene', color="pink", linewidth=2)
    ax.plot(df['day'], df['progesterone'],
            label='Progesterone', color="purple", linewidth=2)
    ax.plot(df['day'], df['ocytocine'],
            label='ocytocine', color="blue", linewidth=2)

    ax.axvline(14, color='gray', linestyle='--', alpha=0.9, label='Ovulation')
    ax.set_title('Female Hormone Variations Over One Cycle (28 days)')
    ax.set_xlabel('Day of cycle')
    ax.set_ylabel('Hormone level')
    ax.legend()
    ax.grid(alpha=0.6)

    plt.tight_layout()
    output = 'matrix_analysis.png'
    plt.savefig(output, dpi=100)
    try:
        plt.show()
    except KeyboardInterrupt:
        print("\nEND")
    finally:
        plt.close()

    print("\nAnalysis complete!")
    print(f"Results saved to: {output}")


def loading() -> None:
    print("LOADING STATUS: Loading programs...")
    ok = check_dependencies()
    if not ok:
        show_install_instructions()
        sys.exit(1)
    show_pip_vs_poetry()
    run_analysis()


if __name__ == "__main__":
    loading()
