import random
import time

# Configuration
N = 100_000_000  # 10^8

def estimate_pi_python(n):
    hits = 0
    print(f"Starting Python pure loop benchmark for N={n}...")
    
    start_time = time.perf_counter()
    
    # Numpy is not used here, we will implement the pure Python version

    # Loop through n iterations, generating random points and counting hits
    for _ in range(n):
        # Use random.random() to generate x and y coordinates in the unit square
        x = random.random()
        y = random.random()
        
        # Check if the point (x, y) is inside the unit circle
        if x*x + y*y <= 1.0:
            hits += 1
    
    end_time = time.perf_counter()
    
    pi_estimate = 4.0 * hits / n
    elapsed_time = end_time - start_time
    
    print(f"Estimated Pi: {pi_estimate}")
    print(f"Absolute Error: {abs(pi_estimate - 3.141592653589793):.6f}")
    print(f"Time elapsed: {elapsed_time:.4f} seconds")

if __name__ == "__main__":
    estimate_pi_python(N)