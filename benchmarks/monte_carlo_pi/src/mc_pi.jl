using Printf

# Configuration
const N = 100_000_000  # 10^8

function estimate_pi_julia(n::Int)
    hits = 0
    
    # The Loop
    for _ in 1:n
        x = rand()
        y = rand()
        
        if x*x + y*y <= 1.0
            hits += 1
        end
    end
    
    return 4.0 * hits / n
end

function run_benchmark()
    println("Warming up JIT...")
    estimate_pi_julia(10)  # Warmup
    
    println("Starting Julia pure loop benchmark for N=$N...")
    
    # GC pass for clean environment
    GC.gc()
    
    # Timing
    time_elapsed = @elapsed begin
        pi_estimate = estimate_pi_julia(N)
    end
    
    # Results
    @printf("Estimated Pi: %f\n", pi_estimate)
    @printf("Absolute Error: %.6f\n", abs(pi_estimate - pi))
    @printf("Time elapsed: %.4f seconds\n", time_elapsed)
end

# Execution
run_benchmark()