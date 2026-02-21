using LinearAlgebra
using Statistics
using DataFrames
using CSV
using Printf

# Configuration
const N_VALUES = [100, 500, 1000, 2000, 3000, 4000, 5000]
const ROUNDS = 3
const OUTPUT_DIR = "./data"
const OUTPUT_FILE = joinpath(OUTPUT_DIR, "julia_results.csv")

function benchmark_julia()
    # 1. Directory Check
    if !isdir(OUTPUT_DIR)
        mkpath(OUTPUT_DIR)
    end

    # 2. WARMUP (CRITICAL!)
    # 强制触发 JIT 编译，避免后续计时包含编译时间
    println("Warming up JIT...")
    dummy_A = rand(10, 10)
    dummy_B = rand(10, 10)
    dummy_C = dummy_A * dummy_B
    println("Warmup complete.")

    results = DataFrame(N = Int[], Time_Julia = Float64[])
    
    println("Starting Julia Benchmark...")

    for n in N_VALUES
        times = Float64[]
        for i in 1:ROUNDS
            # Allocation (Outside timer)
            A = rand(n, n)
            B = rand(n, n)
            
            # Garbage Collection (Optional but recommended for fairness)
            GC.gc()

            # Calculation & Timing
            # @elapsed 返回秒数
            t = @elapsed begin
                C = A * B
            end
            push!(times, t)
        end
        
        avg_time = mean(times)
        @printf("N=%d: %.4fs\n", n, avg_time)
        push!(results, (n, avg_time))
    end

    # Save to CSV
    CSV.write(OUTPUT_FILE, results)
    println("Results saved to $OUTPUT_FILE")
end

# Execution
benchmark_julia()