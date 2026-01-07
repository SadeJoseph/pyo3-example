import random
import time
import statistics
import rust_hybrid

def generate_dataset(n, seed=42):
    random.seed(seed)
    return [random.random() * 100.0 for _ in range(n)]

def benchmark_rust(data, threshold, runs=10, warmup=1):
    # warm-up
    for _ in range(warmup):
        rust_hybrid.filter_sum_above_threshold(data, threshold)

    times = []
    last = None

    for _ in range(runs):
        start = time.perf_counter()
        last = rust_hybrid.filter_sum_above_threshold(data, threshold)
        end = time.perf_counter()
        times.append(end - start)

    return {
        "median": statistics.median(times),
        "min": min(times),
        "max": max(times),
        "checksum": last
    }

def main():
    sizes = [1_000_000, 5_000_000, 10_000_000]
    threshold = 50.0
    runs = 10

    print("Hybrid (Python -> Rust via PyO3): filter + sum")
    print(f"Threshold: {threshold}, Runs: {runs}\n")
    print("size,median_s,min_s,max_s,checksum")

    for n in sizes:
        data = generate_dataset(n, seed=42)  # generate OUTSIDE of timing
        r = benchmark_rust(data, threshold, runs=runs, warmup=1)

        print(f"{n},{r['median']:.6f},{r['min']:.6f},{r['max']:.6f},{r['checksum']:.6f}")

if __name__ == "__main__":
    main()
