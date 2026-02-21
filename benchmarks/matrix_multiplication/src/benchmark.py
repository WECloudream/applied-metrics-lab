import numpy as np
import pandas as pd
import time
import os

# Configuration
N_VALUES = [100, 500, 1000, 2000, 3000, 4000, 5000]
ROUNDS = 3
OUTPUT_DIR = "./data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "python_results.csv")

def benchmark_python():
    results = []
    
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    print(f"Starting Python Benchmark (N={N_VALUES})...")

    for n in N_VALUES:
        times = []
        for _ in range(ROUNDS):
            # 1. Generate Random Matrices A and B (float64)
            A = np.random.rand(n, n)
            B = np.random.rand(n, n)
            
            # 2. Start Timer
            start_time = time.perf_counter()
            
            # 3. Matrix Multiplication
            C = A @ B
            
            # 4. Stop Timer and record duration
            end_time = time.perf_counter()
            times.append(end_time - start_time)
        
        avg_time = np.mean(times)
        print(f"N={n}: {avg_time:.4f}s")
        results.append({"N": n, "Time_Python": avg_time})

    # Save to CSV
    df = pd.DataFrame(results)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    benchmark_python()