import timeit
import random

# --- 1. Реалізація сортування вставками (Insertion Sort) ---
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# --- 2. Реалізація сортування злиттям (Merge Sort) ---
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged

# --- 3. Тестування (Benchmarking) ---
def run_tests():
    # Розміри масивів для тестування
    # 100 - маленький, 1000 - середній, 5000 - великий (для Python-коду)
    # Зверніть увагу: на 10,000+ елементів Insertion Sort буде працювати дуже довго
    sizes = [100, 1000, 5000] 
    
    print(f"{'Algorithm':<20} | {'Size':<10} | {'Time (sec)':<10}")
    print("-" * 45)

    for size in sizes:
        # Генеруємо випадковий список
        data = [random.randint(0, 100_000) for _ in range(size)]
        
        # 1. Insertion Sort
        # Ми робимо копію data[:] щоб сортування не впливало на наступні тесты
        time_insertion = timeit.timeit(lambda: insertion_sort(data[:]), number=5)
        print(f"{'Insertion Sort':<20} | {size:<10} | {time_insertion:.5f}")

        # 2. Merge Sort
        time_merge = timeit.timeit(lambda: merge_sort(data[:]), number=5)
        print(f"{'Merge Sort':<20} | {size:<10} | {time_merge:.5f}")

        # 3. Timsort (Built-in sorted)
        time_timsort = timeit.timeit(lambda: sorted(data[:]), number=5)
        print(f"{'Timsort (Built-in)':<20} | {size:<10} | {time_timsort:.5f}")
        
        print("-" * 45)

if __name__ == "__main__":
    run_tests()