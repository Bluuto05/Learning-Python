'''
Author: Lucia Ulate
KUID: 3173287
Date: 5/01/25
Lab: 9
Last modified: 5/01/25
Purpose: Max Heap Class
'''

class MaxHeap:
    def __init__(self):
        self._heap = []

    def add(self, entry):
            self._heap.append(entry)
            self._upheap(len(self._heap) - 1)

    def _upheap(self, index):
        p_index = (index-1)//2
        if self._heap[index] > self._heap[p_index] and index != 0:
            new = self._heap[p_index]
            self._heap[p_index] = self._heap[index]
            self._heap[index] = new
            self._upheap(p_index)

    def peek(self):
        if len(self._heap) < 1:
            return 'Empty'
        else:
            return self._heap[0]

    def remove(self): 
        if len(self._heap) == 0:
            return None
        if len(self._heap) == 1:
            return self._heap.pop()
        top = self._heap[0]
        self._heap[0] = self._heap.pop()
        self.down(0)
        return top

    def down(self, index):
        biggest = index
        left = 2 * index + 1
        right = 2 * index + 2
        if left < len(self._heap) and self._heap[left] > self._heap[biggest]:
            biggest = left
        if right < len(self._heap) and self._heap[right] > self._heap[biggest]:
            biggest = right
        if biggest != index:
            self._heap[index]

    def heap_length(self):
        return len(self._heap)

    def print_heap(self):
        for index in range(len(self._heap)):
            print(self._heap[index])