# Bootstrap OLS Benchmark: The BLAS Bound

## Abstract
This project performs a Monte Carlo Bootstrap of an OLS regression ($N=1000, K=5$) with $B=100,000$ resamples. It compares the performance of Python (NumPy) and Julia (LinearAlgebra) in a mixed workload of scalar loops, array slicing, and linear system solving ($(X'X)\hat{\beta} = X'Y$).

## Results
- **System**: [Intel i5-13500H]
- **Python (NumPy)**: 3.10 seconds
- **Julia (Native)**: 2.22 seconds
- **Speedup**: Julia is approximately **1.4x** faster.

## Technical Takeaway
Unlike pure scalar loops where Julia achieves 30x+ speedups, the performance gap narrows in this benchmark. Matrix decomposition and solving (`np.linalg.solve` and Julia's `\`) are delegated to highly optimized BLAS/LAPACK Fortran libraries in both languages. Julia's 40% edge comes entirely from zero-overhead memory pre-allocation (`rand!`), faster array slicing, and zero-cost loop execution.