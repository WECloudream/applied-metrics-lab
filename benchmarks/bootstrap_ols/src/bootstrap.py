import numpy as np
import time

# Configuration
N = 1000
K = 5
B = 100_000

def dgp(N, K):
    """Data Generating Process"""
    np.random.seed(42)
    X = np.random.randn(N, K)
    true_beta = np.arange(1, K + 1) # true_beta = [1, 2, 3, 4, 5]
    y = X @ true_beta + np.random.randn(N)
    return X, y

def bootstrap_python():
    X, y = dgp(N, K)
    
    print(f"Starting Python Bootstrap OLS (N={N}, K={K}, B={B})...")
    
    # Pre-allocate memory for bootstrap estimates
    # Create an empty array to store the bootstrap estimates of beta, with shape (B, K)
    beta_hat = np.empty((B, K))
    
    start_time = time.perf_counter()
    
    for i in range(B):
        # Randomly sample with replacement from the indices of the original data
        # Generate a random sample of indices from 0 to N-1, with size N and replacement
        idx = np.random.choice(N, size=N, replace=True)
        
        # Create the bootstrap sample of X and y using the sampled indices
        X_boot = X[idx]
        y_boot = y[idx]
        
        # Calculate X'X and X'y for the bootstrap sample
        XtX = X_boot.T @ X_boot
        Xty = X_boot.T @ y_boot
        
        # Solve for beta_hat using np.linalg.solve, which is more efficient and numerically stable than np.linalg.inv
        beta_hat[i] = np.linalg.solve(XtX, Xty)
        
    end_time = time.perf_counter()
    
    # Calculate the bootstrap standard errors as the standard deviation of the bootstrap estimates across the B samples
    boot_se = np.std(beta_hat, axis=0)
    
    elapsed_time = end_time - start_time
    print(f"Time elapsed: {elapsed_time:.4f} seconds")
    print(f"Bootstrap SEs: {boot_se}")

if __name__ == "__main__":
    bootstrap_python()