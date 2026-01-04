import heapq

def merge_k_lists(lists):
    # Мінімальна купа для зберігання поточних елементів
    min_heap = []
    
    # 1. Додаємо перший елемент з кожного списку в купу
    # Зберігаємо кортеж: (значення, індекс_списку, індекс_елемента_в_списку)
    for i, lst in enumerate(lists):
        if lst: # Перевірка, чи список не пустий
            heapq.heappush(min_heap, (lst[0], i, 0))
    
    merged_list = []
    
    # 2. Поки купа не пуста
    while min_heap:
        # Витягуємо найменший елемент з купи
        val, list_idx, element_idx = heapq.heappop(min_heap)
        merged_list.append(val)
        
        # 3. Якщо в тому списку, звідки ми взяли елемент, ще є числа,
        # додаємо наступне число з того ж списку в купу
        if element_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][element_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, element_idx + 1))
            
    return merged_list

# Тестування
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Вхідні списки:", lists)
print("Відсортований список:", merged_list)