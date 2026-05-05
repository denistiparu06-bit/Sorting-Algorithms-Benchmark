import time
import random
import csv
import sys

sys.setrecursionlimit(2000000)

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        arr[:] = quick_sort(left) + middle + quick_sort(right)
        return arr

def tim_sort(arr):
    arr.sort()

def generate_data(size, data_type):
    if data_type == "random":
        return [random.randint(0, size * 10) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reversed":
        return list(range(size, 0, -1))
    elif data_type == "almost_sorted":
        arr = list(range(size))
        swaps = max(1, int(size * 0.02))
        for _ in range(swaps):
            idx1, idx2 = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
        return arr
    elif data_type == "flat":
        return [random.randint(1, 3) for _ in range(size)]

def run_benchmarks():
    sizes = [1000, 10000, 100000, 1000000] 
    types = ["random", "sorted", "reversed", "almost_sorted", "flat"]
    
    algorithms = {
        "Merge": merge_sort,
        "Quick": quick_sort,
        "TimSort": tim_sort
    }

    with open("benchmark_results.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Algorithm", "Array Size", "Time", "Array Type", "Generated Array"])

        for size in sizes:
            for t in types:
                original_arr = generate_data(size, t)
                
                for algo_name, algo_func in algorithms.items():
                    arr_copy = original_arr.copy()
                    
                    start_time = time.perf_counter()
                    algo_func(arr_copy)
                    end_time = time.perf_counter()
                    
                    elapsed_time = end_time - start_time
                    
                    if size <= 20:
                        arr_str = str(original_arr)
                    else:
                        arr_str = "[Array too large to print]"

                    writer.writerow([algo_name, size, f"{elapsed_time:.6f}", t, arr_str])
                    print(f"Finished {algo_name} on {t} array of size {size}")

if __name__ == "__main__":
    run_benchmarks()