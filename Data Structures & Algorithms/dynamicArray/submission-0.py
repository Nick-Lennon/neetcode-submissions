class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.arr = [0] * self.capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n


    def pushback(self, n: int) -> None:
        #call resize if pushback is going to overflow the list.
        if self.getSize() == self.getCapacity():
            self.resize()

        self.arr[self.length] = n
        self.length += 1

    def popback(self) -> int:
        if self.length > 0:
            # soft delete the last element
            self.length -= 1

        # return the popped element
        return self.arr[self.length]
 

    def resize(self) -> None:
        self.capacity = 2 * self.capacity
        newarr = [0] * self.capacity

        for index in range(self.length):
            newarr[index] = self.arr[index]

        self.arr = newarr       #important!!
        


    def getSize(self) -> int:
        return self.length
        
    
    def getCapacity(self) -> int:
        return self.capacity
