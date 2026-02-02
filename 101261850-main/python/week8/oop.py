


class Jar:
    def __init__(self, capacity):
        if capacity < 0 :
            raise ValueError("Capacity must be non-negative.")
        self._capacity = capacity
        self._size = 0

    def __str__(self,):

        return"🍪"*self._size
    def deposit(self , n):
        if self._size + n > self._capacity:
            raise ValueError("Too many cookies!")
        self._size += n
    def withdraw(self, n):
        n_cockie = []
        for i in range(n):
            n_cockie.pop()
        return n_cockie
    @property
    def capacity(self):
        self._capacity
    @property
    def size(self):
        self._size
