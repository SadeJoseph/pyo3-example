import random
import time
import statistics

# Workload 
def filter_sum(data, threshold):
    total = 0.0
    for x in data:
        if x > threshold:
            total += x
    return total

# Benchmark helper 
def benchmark(fn, data, threshold, runs=10, warmup=1):
    # warm-up (not recorded)
    for _ in range(warmup):
        fn(data, threshold)

    times = []
    for _ in range(runs):
        start = time.perf_counter()
        fn(data, threshold)
        end = time.perf_counter()
        times.append(end - start)

    return {
        "median": statistics.median(times),
        "min": min(times),
        "max": max(times),
        "all_times": times
    }

def generate_dataset(n, seed=42):
    random.seed(seed)
    # floats between 0 and 100
    return [random.random() * 100.0 for _ in range(n)]

def main():
    sizes = [1_000_000, 5_000_000, 10_000_000]
    threshold = 50.0
    runs = 10

    print("Python baseline: filter + sum")
    print(f"Threshold: {threshold}, Runs: {runs}\n")
    print("size,median_s,min_s,max_s")

    for n in sizes:
        # dataset generation OUTSIDE of  timing
        data = generate_dataset(n, seed=42)

        result = benchmark(filter_sum, data, threshold, runs=runs, warmup=1)

        print(f"{n},{result['median']:.6f},{result['min']:.6f},{result['max']:.6f}")

if __name__ == "__main__":
    main()
