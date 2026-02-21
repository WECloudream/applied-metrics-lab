using DataFrames
using Statistics
using Random
using Printf

# Configuration
const N = 10_000_000
const K_GROUPS = 1000

function demeaning_julia()
    println("Generating data (N=$N, Groups=$K_GROUPS)...")
    
    # 1. Data Generation
    Random.seed!(42)
    df = DataFrame(
        id = rand(1:K_GROUPS, N),
        y = randn(N)
    )
    
    # 2. Warmup JIT (Never skip this!)
    println("Warming up JIT...")
    df_warmup = DataFrame(id = rand(1:10, 100), y = randn(100))
    transform!(groupby(df_warmup, :id), :y => (x -> x .- mean(x)) => :y_demeaned)
    
    println("Starting Julia De-meaning Benchmark...")
    GC.gc() # 强制垃圾回收，保证测试公平
    
    # 3. The Benchmark
    time_elapsed = @elapsed begin
        # 核心逻辑：按 id 分组，对 y 执行去均值，并将结果存入 y_demeaned
        transform!(groupby(df, :id), :y => (x -> x .- mean(x)) => :y_demeaned)
    end
    
    @printf("Time elapsed: %.4f seconds\n", time_elapsed)
    
    # Check if mean is practically zero
    mean_of_demeaned = mean(df.y_demeaned)
    @printf("Global mean of demeaned y (should be ~0): %.8e\n", mean_of_demeaned)
end

# Execution
demeaning_julia()