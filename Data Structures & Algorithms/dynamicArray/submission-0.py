class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.listing = [0] * capacity

    def get(self, i: int) -> int:
        return self.listing[i]

    def set(self, i: int, n: int) -> None:
        self.listing[i] = n

    def pushback(self, n: int) -> None:
        if self.length == self.capacity:
            self.resize()
        self.listing[self.length] = n
        self.length += 1

    def popback(self) -> int:
        self.length -= 1
        return self.listing[self.length]

    def resize(self) -> None:
        self.capacity *= 2
        new_listing = [0] * self.capacity
        for i in range(self.length):
            new_listing[i] = self.listing[i]
        self.listing = new_listing

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity