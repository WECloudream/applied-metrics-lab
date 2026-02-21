import pandas as pd
import numpy as np
import time

# Configuration
N = 10_000_000
K_GROUPS = 1000

def demeaning_python():
    print(f"Generating data (N={N:,}, Groups={K_GROUPS})...")
    
    # 1. Data Generation (Outside timer)
    np.random.seed(42)
    df = pd.DataFrame({
        'id': np.random.randint(1, K_GROUPS + 1, size=N),
        'y': np.random.randn(N)
    })
    
    print("Starting Python De-meaning Benchmark...")
    
    start_time = time.perf_counter()
    
    # Use groupby and transform to compute group means and demean the 'y' column
    group_means = df.groupby('id')['y'].transform('mean')
    df['y_demeaned'] = df['y'] - group_means
    
    end_time = time.perf_counter()
    
    elapsed_time = end_time - start_time
    print(f"Time elapsed: {elapsed_time:.4f} seconds")
    
    # Check if the mean of the demeaned column is practically zero
    mean_of_demeaned = df['y_demeaned'].mean()
    print(f"Global mean of demeaned y (should be ~0): {mean_of_demeaned:.8e}")

if __name__ == "__main__":
    demeaning_python()