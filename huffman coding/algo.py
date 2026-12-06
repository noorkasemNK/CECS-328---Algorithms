import heapq
from collections import Counter
import os


def calculate_huffman_length(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = f.read()

        if not data:
            return 0


        frequencies = Counter(data)


        heap = [[freq, [char, ""]] for char, freq in frequencies.items()]
        heapq.heapify(heap)


        if len(frequencies) == 1:
            return sum(frequencies.values())


        nodes = list(frequencies.values())
        heapq.heapify(nodes)

        total_bits = 0
        while len(nodes) > 1:

            lo = heapq.heappop(nodes)
            hi = heapq.heappop(nodes)


            total_bits += lo + hi


            heapq.heappush(nodes, lo + hi)

        return total_bits

    except FileNotFoundError:
        return f"File {filename} not found."

for i in range(1, 11):
    file_name = f"{i}.txt"
    result = calculate_huffman_length(file_name)
    print(f"{file_name}: {result} bits")