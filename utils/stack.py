class HistoryStack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self._data:
            return self._data.pop()
        return None

    def peek(self):
        if self._data:
            return self._data[-1]
        return None

    def is_empty(self):
        return len(self._data) == 0

    def get_all(self):
        return list(self._data)
