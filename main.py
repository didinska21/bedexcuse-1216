"""Write the competition entry line to /output/entry.txt.

Mechanism: the bed argues like a jealous contract lawyer -- it does
not deny the gym promise, it outranks it with prior commitment and
written evidence. Quoting the mattress tag's 'do not remove' turns a
regulatory label into a binding clause, so staying in bed becomes
legal compliance rather than laziness.
"""

from pathlib import Path


# Final line (117 of 280 characters): written as exact bytes,
# one line, no trailing newline.
entry = b"You promised the gym you'd come at dawn, but you promised me first, in writing, on the mattress tag: 'do not remove.'"
def main() -> None:
    """Write the entry as exact bytes: one line, no trailing newline."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry)


if __name__ == "__main__":
    main()
