"""Writes the one-line excuse about being late to /output/entry.txt."""

from pathlib import Path

LINE = "Sorry I'm late. A raccoon opened a Honda in the parking lot and I had to see how it ended."

# Ensure /output directory exists
Path("/output").mkdir(parents=True, exist_ok=True)

# Write the line with trailing newline to /output/entry.txt
Path("/output/entry.txt").write_text(LINE + "\n")

# Print the line
print(LINE)