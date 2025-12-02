#Kaitlyn Bedgood KU ID 3190399
#Due 4/28/2025

class Maxheap:
    """
    Largest element is placed at root, complete tree structure.
    Initializes an empty list named _heap
    """

    def __init__(self):
        self._heap = []

    def add(self, entry):
        """
        Adds new entry by using append and then calls the private method 
        _upheap
        """
        self._heap.append(entry)
        self._upheap(len(self._heap)-1)

    def _upheap(self, index):
        """
        Moves the element with the larger entry up the heap, 
        this is done recursively
        """
        if index == 0:
            return
        parent = (index-1)//2
        if self._heap[index] > self._heap[parent]:
            self._heap[index], self._heap[parent] = self._heap[parent], self._heap[index]
            self._upheap(parent)

    def remove_root(self):
        """
        Removes and returns the root if heap is not empty.
        Calls the private method _downheap to keep the heap in the correct order
        """
        if len(self._heap) == 0:
            raise IndexError("Heap is empty")
        
        largest = self._heap[0]
        self._heap[0] = self._heap[-1]
        self._heap.pop()

        if len(self._heap) > 0:
            self._downheap(0)
        return largest

    def _downheap(self, index):
        """
        Moves the element with smaller entry down the heap.
        This is done recursively
        """
        left_child = 2*index + 1
        right_child = 2*index +2
        largest = index

        if left_child < len(self._heap) and self._heap[left_child] > self._heap[largest]:
            largest = left_child
        if right_child < len(self._heap) and self._heap[right_child] > self._heap[largest]:
            largest = right_child
        
        if largest != index:
            self._heap[index], self._heap[largest] = self._heap[largest], self._heap[index]
            self._downheap(largest)

    def peek(self):
        """
        If heap is not empty the entry at index 0 is returned
        """
        if len(self._heap) == 0:
            raise IndexError("Heap is empty")
        return self._heap[0]