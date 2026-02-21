using LinearAlgebra
using Random
using Statistics
using Printf

# Configuration
const N = 1000
const K = 5
const B = 100_000

function dgp(n, k)
    Random.seed!(42)
    X = randn(n, k)
    true_beta = collect(1.0:k)
    y = X * true_beta + randn(n)
    return X, y
end

function bootstrap_julia()
    X, y = dgp(N, K)
    
    # 1. Pre-allocate memory
    beta_hat = Matrix{Float64}(undef, B, K)
    idx = Vector{Int}(undef, N) # Pre-allocate index array
    
    # 2. Warmup JIT
    println("Warming up JIT...")
    for i in 1:5
        rand!(idx, 1:N)
        X_boot = X[idx, :]
        y_boot = y[idx]
        beta_hat[1, :] = (X_boot' * X_boot) \ (X_boot' * y_boot)
    end
    
    println("Starting Julia Bootstrap OLS (N=$N, K=$K, B=$B)...")
    GC.gc()
    
    # 3. The Loop
    time_elapsed = @elapsed begin
        @inbounds for i in 1:B
            # Fill the pre-allocated idx array with random integers
            rand!(idx, 1:N)
            
            X_boot = X[idx, :]
            y_boot = y[idx]
            
            # The backslash operator (\) is the optimized solver
            beta_hat[i, :] = (X_boot' * X_boot) \ (X_boot' * y_boot)
        end
    end
    
    # 4. Calculate Standard Errors
    boot_se = std(beta_hat, dims=1)
    
    @printf("Time elapsed: %.4f seconds\n", time_elapsed)
    println("Bootstrap SEs: ", boot_se)
end

# Execution
bootstrap_julia()