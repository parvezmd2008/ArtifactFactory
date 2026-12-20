"""Collect report data and build all four artifacts."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BUILDERS = (
    "input_builder.py",
    "chart_generator.py",
    "docx_builder.py",
    "xlsx_builder.py",
    "pptx_builder.py",
)


def main():
    (ROOT / "output").mkdir(exist_ok=True)
    for builder in BUILDERS:
        subprocess.run(
            [sys.executable, str(ROOT / "builders" / builder)],
            cwd=ROOT,
            check=True,
        )
    print("\nAll artifacts generated successfully.")


if __name__ == "__main__":
    main()
