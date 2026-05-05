# Sorting Algorithms Benchmark Analysis

### Experiment Overview
This experiment compares the performance of several sorting algorithms (Merge Sort, Quick Sort, TimSort, and O(n^2) algorithms like Bubble, Insertion, and Selection Sort) across various array sizes (from 10 to 1,000,000 elements) and structures (random, sorted, reversed, almost sorted, and flat). 

### Analysis of Results
The observed behaviors are entirely in accordance with theoretical expectations regarding time complexities:

1. **The O(n^2) Limitations:** For small arrays (10-100 elements), algorithms like Bubble Sort, Insertion Sort, and Selection Sort executed quickly. However, as expected from their O(n^2) time complexity, they became impractically slow for medium and large datasets. Because of this, they were excluded from the 1,000,000 element test runs to prevent system lockups.

2. **Merge Sort Consistency:** Merge Sort demonstrated highly consistent execution times across all array types (random, sorted, reversed, etc.) for large datasets. This perfectly aligns with its guaranteed O(n log n) time complexity, as it divides and merges the array regardless of the initial order of the elements.

3. **Quick Sort Performance:** Quick Sort performed exceptionally well on large random datasets. Because the implementation uses the middle element as the pivot, it successfully avoided the O(n^2) worst-case scenario that usually happens when standard Quick Sort attempts to sort already-sorted or reversed arrays.

4. **TimSort Superiority:** TimSort (Python's default `.sort()`) was the fastest algorithm across all test cases by a significant margin. The data clearly shows its adaptive nature: on the 1,000,000 element sorted and almost_sorted arrays, it executed in a fraction of a second (often under 0.05s). This confirms its best-case O(n) time complexity for already ordered data, combined with the heavy optimizations of its underlying C implementation.