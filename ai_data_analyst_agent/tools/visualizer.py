import matplotlib.pyplot as plt
import os

def generate_histogram(df, col, output_dir="outputs/charts"):
    os.makedirs(output_dir, exist_ok=True)
    plt.figure()
    df[col].hist()
    filename = f"{col}.png"
    path = os.path.join(output_dir, filename)
    plt.savefig(path)
    plt.close()
    return path
