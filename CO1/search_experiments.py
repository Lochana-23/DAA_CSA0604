import random
import time
import csv
import statistics
import matplotlib.pyplot as plt

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1



def binary_search_recursive(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search_recursive(arr, target, low, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, high)


def hash_search(hash_table, target):
    return hash_table.get(target, -1)


def measure_preprocessing(function, repeats=5):
    times = []

    for _ in range(repeats):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        times.append(end - start)

    return statistics.median(times)



def measure_lookup(function, repeats):
    # Warm-up call
    function()

    start = time.perf_counter()

    for _ in range(repeats):
        function()

    end = time.perf_counter()

    return (end - start) / repeats


dataset_sizes = [1000, 10000, 100000, 1000000]

results = []

print("\nDAA SEARCH ALGORITHM EXPERIMENT")
print("=" * 90)

print(
    f"{'Records':<12}"
    f"{'Linear (s)':<18}"
    f"{'Binary (s)':<18}"
    f"{'Hash (s)':<18}"
)

print("-" * 90)


for n in dataset_sizes:

    # Create unique student IDs in reverse order.
    # The target is at the end, making linear search
    # perform its worst-case scan.

    data = list(range(n))
    random.Random(42).shuffle(data)
    
     target = data[-1]

    sorted_data = sorted(data)

    sorting_time = measure_preprocessing(
        lambda: sorted(data)
    )

  
    hash_table = {value: index for index, value in enumerate(data)}

    hash_build_time = measure_preprocessing(
        lambda: {value: index for index, value in enumerate(data)}
    )

    
    linear_result = linear_search(data, target)

    binary_result = binary_search_recursive(
        sorted_data, target, 0, len(sorted_data) - 1
    )

    hash_result = hash_search(hash_table, target)

    assert linear_result != -1
    assert binary_result != -1
    assert hash_result != -1

    # Test a record that does not exist
    missing_target = -1

    assert linear_search(data, missing_target) == -1

    assert binary_search_recursive(
        sorted_data,
        missing_target,
        0,
        len(sorted_data) - 1
    ) == -1

    assert hash_search(hash_table, missing_target) == -1

    # Test empty datasets
    assert linear_search([], 0) == -1

    assert binary_search_recursive([], 0, 0, -1) == -1

    assert hash_search({}, 0) == -1

    # Test first and last elements
    for test_target in (data[0], data[-1]):

        assert linear_search(data, test_target) != -1

        assert binary_search_recursive(
            sorted_data,
            test_target,
            0,
            len(sorted_data) - 1
        ) != -1

        assert hash_search(hash_table, test_target) != -1

  
    # Use more repetitions for faster algorithms.
    # Linear search repetitions decrease as n increases.
    linear_repeats = max(3, min(1000, 2_000_000 // n))

    binary_repeats = 10000
    hash_repeats = 10000

    linear_time = measure_lookup(
        lambda: linear_search(data, target),
        linear_repeats
    )

    binary_time = measure_lookup(
        lambda: binary_search_recursive(
            sorted_data, target, 0, len(sorted_data) - 1
        ),
        binary_repeats
    )

    hash_time = measure_lookup(
        lambda: hash_search(hash_table, target),
        hash_repeats
    )

   
    results.append({
        "Records": n,
        "Sorting_Preprocessing_Time": sorting_time,
        "Hash_Preprocessing_Time": hash_build_time,
        "Linear_Lookup_Time": linear_time,
        "Binary_Lookup_Time": binary_time,
        "Hash_Lookup_Time": hash_time
    })

    print(
        f"{n:<12}"
        f"{linear_time:<18.10g}"
        f"{binary_time:<18.10g}"
        f"{hash_time:<18.10g}"
    )


print("\nPREPROCESSING TIME RESULTS")
print("=" * 65)

print(
    f"{'Records':<15}"
    f"{'Sorting (s)':<22}"
    f"{'Hash Building (s)':<22}"
)

print("-" * 65)

for row in results:
    print(
        f"{row['Records']:<15}"
        f"{row['Sorting_Preprocessing_Time']:<22.10g}"
        f"{row['Hash_Preprocessing_Time']:<22.10g}"
    )



csv_filename = "daa_experiment_results.csv"

with open(csv_filename, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\nCSV file saved:", csv_filename)



sizes = [row["Records"] for row in results]

linear_times = [row["Linear_Lookup_Time"] for row in results]
binary_times = [row["Binary_Lookup_Time"] for row in results]
hash_times = [row["Hash_Lookup_Time"] for row in results]

plt.figure(figsize=(10, 6))

plt.plot(sizes, linear_times, marker="o", label="Linear Search")
plt.plot(sizes, binary_times, marker="s", label="Recursive Binary Search")
plt.plot(sizes, hash_times, marker="^", label="Hash Table Search")

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Number of Student Records")
plt.ylabel("Average Lookup Time (seconds)")

plt.title("Lookup Time Comparison of Search Algorithms")

plt.legend()
plt.grid(True, which="both")

plt.tight_layout()
plt.savefig("lookup_time_comparison.png", dpi=300)
plt.show()


sorting_times = [
    row["Sorting_Preprocessing_Time"] for row in results
]

hash_build_times = [
    row["Hash_Preprocessing_Time"] for row in results
]

plt.figure(figsize=(10, 6))

plt.plot(sizes, sorting_times, marker="o", label="Sorting for Binary Search")
plt.plot(sizes, hash_build_times, marker="s", label="Hash Table Construction")

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Number of Student Records")
plt.ylabel("Preprocessing Time (seconds)")

plt.title("Preprocessing Time Comparison")

plt.legend()
plt.grid(True, which="both")

plt.tight_layout()
plt.savefig("preprocessing_time_comparison.png", dpi=300)
plt.show()


# --------------------------------------------------
# 11. GRAPH 3: TOTAL PREPARATION + ONE LOOKUP
# --------------------------------------------------

binary_total = [
    row["Sorting_Preprocessing_Time"] + row["Binary_Lookup_Time"]
    for row in results
]

hash_total = [
    row["Hash_Preprocessing_Time"] + row["Hash_Lookup_Time"]
    for row in results
]

plt.figure(figsize=(10, 6))

plt.plot(sizes, binary_total, marker="o", label="Sort + One Binary Lookup")
plt.plot(sizes, hash_total, marker="s", label="Build Hash + One Lookup")

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Number of Student Records")
plt.ylabel("Preparation + One Lookup (seconds)")

plt.title("Total Preprocessing and One Lookup Time")

plt.legend()
plt.grid(True, which="both")

plt.tight_layout()
plt.savefig("total_preprocessing_lookup_comparison.png", dpi=300)
plt.show()


print("\nALL EXPERIMENTS COMPLETED SUCCESSFULLY.")
print("Three graphs and one CSV file have been generated.")
