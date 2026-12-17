import os
from pathlib import Path

# The confession: the README was honest, just missing its footnotes.
LINE = (
    "It works on my machine because my machine is the only witness "
    "I could bribe with cached dependencies, three undocumented env "
    "vars, and the exact moon phase I tested under."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
