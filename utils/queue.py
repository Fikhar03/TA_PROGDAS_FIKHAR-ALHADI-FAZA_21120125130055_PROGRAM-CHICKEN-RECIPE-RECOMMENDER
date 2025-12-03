from collections import deque

class RekomendasiQueue:
    def __init__(self):
        self._antrian = deque()

    def enqueue(self, item):
        self._antrian.append(item)

    def dequeue(self):
        if self._antrian:
            return self._antrian.popleft()
        return None

    def is_empty(self):
        return len(self._antrian) == 0

    def reset(self):
        self._antrian.clear()

    def semua(self):
        return list(self._antrian)
