from pathlib import Path


# Final line (117 of 280 characters): written as exact bytes,
# one line, no trailing newline.
entry = b"You promised the gym you'd come at dawn, but you promised me first, in writing, on the mattress tag: 'do not remove.'"
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
