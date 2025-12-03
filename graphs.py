import matplotlib.pyplot as plt
import pandas as pd
import re

# ---------------------------
# Load + Parse the log file
# ---------------------------

def parse_log_line(line):
    """Parses lines in key=value,key=value format"""
    pairs = line.strip().split(',')
    data = {}
    for p in pairs:
        key, value = p.split('=')
        data[key] = float(value)
    return data

def load_csv_like_log(path):
    rows = []
    with open(path, 'r') as f:
        for line in f:
            if "=" in line:
                rows.append(parse_log_line(line))
    return pd.DataFrame(rows)

# ---------------------------
# Main
# ---------------------------

file_path = "test.csv"   # <--- change this to your file name

df = load_csv_like_log(file_path)

# Create a time column (index-based)
df["t"] = df.index * 0.1  # 0.1s if logged at 10Hz – adjust if needed

print("Loaded dataframe:")
print(df.head())

# ---------------------------
# Plots
# ---------------------------

# --- 1. Robot Path (X vs Y) ---
plt.figure()
plt.plot(df["x"], df["y"])
plt.xlabel("X position")
plt.ylabel("Y position")
plt.title("Robot Path (X vs Y)")
plt.grid(True)
plt.axis("equal")

# --- 2. Heading vs Time ---
plt.figure()
plt.plot(df["t"], df["heading"])
plt.xlabel("Time (s)")
plt.ylabel("Heading (deg)")
plt.title("Heading Over Time")
plt.grid(True)

# --- 3. Loop Time vs Time ---
plt.figure()
plt.plot(df["t"], df["loopMs"])
plt.xlabel("Time (s)")
plt.ylabel("Loop Time (ms)")
plt.title("Loop Execution Time")
plt.grid(True)

# --- 4. X, Y, Heading separate plots ---
plt.figure()
plt.plot(df["t"], df["x"], label="x")
plt.plot(df["t"], df["y"], label="y")
plt.plot(df["t"], df["heading"], label="heading")
plt.xlabel("Time (s)")
plt.ylabel("Value")
plt.title("X / Y / Heading Over Time")
plt.legend()
plt.grid(True)

plt.show()
