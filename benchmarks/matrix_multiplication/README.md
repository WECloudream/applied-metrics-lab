# Matrix Multiplication Benchmark: Julia vs Python

![Benchmark Plot](./plots/benchmark_comparison.png)

## Abstract
This project benchmarks the performance of matrix multiplication ($C = A \times B$) between **Python (NumPy)** and **Julia (Native)**. The benchmark tests matrix sizes $N$ ranging from 100 to 5000.

## Results
- **System**: [Intel i5-12500H]
- **Python Time (N=5000)**: 1.87s
- **Julia Time (N=5000)**: 1.39s
- **Speedup**: Julia is approximately **1.35x** faster than Python (NumPy) for large dense matrices.

Both languages utilize optimized BLAS backends, resulting in $O(N^3)$ complexity (parallel lines in log-log scale). However, Julia demonstrates lower overhead and better memory management.

## Project Structure
- `src/`: Source code for benchmarks.
- `data/`: Generated CSV results.
- `plots/`: Visualization of the comparison.

## Usage

### 1. Python Benchmark
```bash
pip install -r requirements.txt
python src/benchmark.py
```

### 2.Julia Benchmark
```bash
julia src/benchmark.jl
```

### 3.Generate Plot
```bash
python src/plot_results.py
```