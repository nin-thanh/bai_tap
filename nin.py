import math
import time
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

def numpy_sort(L):
    return np.sort(L)

def merge_sort(L):
    def abc (L1, L2):
        temp = []
        i, j = 0, 0
        a = len(L1)
        b = len(L2)
        while i != a and j != b:
            if L1[i] < L2[j]:
                temp.append(L1[i])
                i = i + 1 
            else:
                temp.append(L2[j])
                j = j + 1
        if i == a:
            temp = temp + L2[j:]
        elif j == b:
            temp = temp + L1[i:]
        return temp

    def xyz(a, b):
        if a == b:
            return [L[a]]
        middle = (a + b) // 2
        return abc(xyz(a, middle), xyz(middle + 1, b))

    return xyz(0, len(L) - 1)

def quick_sort(L):
    def median_of_three(a, b, c):
        if a < b:
            if b < c:
                return b
            return c if a < c else a
        else:
            if a < c:
                return a
            return c if b < c else b

    def partition(low, high):
        mid = (low + high) // 2
        pivot = median_of_three(L[low], L[mid], L[high])

        if pivot == L[mid]:
            L[mid], L[high] = L[high], L[mid]
        elif pivot == L[low]:
            L[low], L[high] = L[high], L[low]

        i = low - 1
        for j in range(low, high):
            if L[j] <= pivot:
                i += 1
                L[i], L[j] = L[j], L[i]

        L[i+1], L[high] = L[high], L[i+1]
        return i + 1

    def helper(low, high):
        while low < high:
            pi = partition(low, high)
            if pi - low < high - pi:
                helper(low, pi - 1)
                low = pi + 1
            else:
                helper(pi + 1, high)
                high = pi - 1

    helper(0, len(L) - 1)
    return L

def heap_sort(L):
    n = len(L)

    def heapify(n, i):
        while True:
            largest = i
            left = 2*i + 1
            right = 2*i + 2

            if left < n and L[left] > L[largest]:
                largest = left

            if right < n and L[right] > L[largest]:
                largest = right

            if largest == i:
                break

            L[i], L[largest] = L[largest], L[i]
            i = largest

    for i in range(n//2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n-1, 0, -1):
        L[0], L[i] = L[i], L[0]
        heapify(i, 0)

    return L

def get_time(f, data, results):
    overall = 0 
    for i in data:
        arr = i.copy()
        a = time.time()
        f(arr)
        b = time.time()
        results.append(b - a)
        overall = overall + b - a
    results.append(overall)

n = 1000000
N1 = np.sort(np.random.randint(0, n**2, n))
N2 = np.sort(np.random.randint(0, n**2, n))[::-1]
N3 = np.random.randint(0, n**2, n)
N4 = np.random.randint(0, n**2, n)
N5 = np.random.randint(0, n**2, n)
N6 = np.random.uniform(0, n**2, n)
N7 = np.random.uniform(0, n**2, n)
N8 = np.random.uniform(0, n**2, n)
N9 = np.random.uniform(0, n**2, n)
N10 = np.random.uniform(0, n**2, n)

data_set = [N1, N2, N3, N4, N5, N6, N7, N8, N9, N10]

numpy_results = []
merge_results = []
quick_results = []
heap_results = []

get_time(numpy_sort, data_set, numpy_results)
get_time(merge_sort, data_set, merge_results)
get_time(quick_sort, data_set, quick_results)
get_time(heap_sort, data_set, heap_results)

labels = [f"N{i}" for i in range(1, 11)] + ["Total"]

df = pd.DataFrame({
    "Dataset": labels,
    "NumPy Sort": numpy_results,
    "Merge Sort": merge_results,
    "Quick Sort": quick_results,
    "Heap Sort": heap_results
})

print(df)