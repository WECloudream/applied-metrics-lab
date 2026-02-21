# Monte Carlo Pi Estimation Benchmark: The Loop Tax

## Abstract
This project demonstrates the extreme performance disparity between **Python** and **Julia** when executing heavily scalar and loop-based operations (without vectorization). We estimate the value of $\pi$ using a Monte Carlo simulation with $N = 10^8$ iterations.

## Benchmark Results
- **System**: [Intel i5-13500H]
- **Python Time**: 8.23 seconds
- **Julia Time**: 0.23 seconds
- **Speedup**: Julia is approximately **36x** faster than pure Python.

## Technical Takeaway
Python suffers from significant interpreter overhead and dynamic type checking (`PyObject` overhead) during raw `for` loops. Julia, via its LLVM JIT compiler, translates the code into heavily optimized, unboxed machine instructions (PTX/Assembly), achieving near-C performance while maintaining high-level syntax.

## Run it Yourself
Python: `python src/mc_pi.py`
Julia: `julia src/mc_pi.jl`