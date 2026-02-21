import pandas as pd
import matplotlib.pyplot as plt
import os

# Paths
DATA_DIR = "./data"
PLOT_DIR = "./plots"
PY_RES = os.path.join(DATA_DIR, "python_results.csv")
JL_RES = os.path.join(DATA_DIR, "julia_results.csv")
OUTPUT_PLOT = os.path.join(PLOT_DIR, "benchmark_comparison.png")

def plot_benchmark():
    # 1. Check Files
    if not os.path.exists(PY_RES) or not os.path.exists(JL_RES):
        print("Error: Result files not found. Run benchmarks first.")
        return

    # 2. Load Data
    df_py = pd.read_csv(PY_RES)
    df_jl = pd.read_csv(JL_RES)

    # 3. Setup Plot
    if not os.path.exists(PLOT_DIR):
        os.makedirs(PLOT_DIR)

    plt.style.use('seaborn-v0_8-whitegrid') # 如果报错，试用 'ggplot'
    plt.figure(figsize=(10, 6))

    # 4. Plot Lines
    plt.plot(df_py['N'], df_py['Time_Python'], 
             marker='o', label='Python (NumPy)', color='tab:blue', linewidth=2)
    plt.plot(df_jl['N'], df_jl['Time_Julia'], 
             marker='s', label='Julia (Native)', color='tab:red', linewidth=2, linestyle='--')

    # 5. Formatting (The Academic Standard)
    plt.title('Matrix Multiplication Benchmark: Python vs Julia', fontsize=14, fontweight='bold')
    plt.xlabel('Matrix Size (N)', fontsize=12)
    plt.ylabel('Execution Time (seconds)', fontsize=12)
    plt.legend(fontsize=11)
    
    # Critical: Log Scale
    plt.xscale('log')
    plt.yscale('log')
    
    # 6. Save
    plt.tight_layout()
    plt.savefig(OUTPUT_PLOT, dpi=300) # 300 DPI is required for papers
    print(f"Plot saved to {OUTPUT_PLOT}")

if __name__ == "__main__":
    plot_benchmark()