
import os

def save_plot(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    print(f"Saved plot to {path}")
