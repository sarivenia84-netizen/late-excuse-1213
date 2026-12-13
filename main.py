import os
import sys

LINE = "Sorry I'm late. A raccoon opened a Honda in the parking lot and I had to see how it ended."

# Ensure /output directory exists
os.makedirs("/output", exist_ok=True)

# Write the line with trailing newline to /output/entry.txt
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")

# Print the line
print(LINE)