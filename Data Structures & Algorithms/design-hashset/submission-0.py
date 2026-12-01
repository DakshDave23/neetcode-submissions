class MyHashSet:

    def __init__(self):
        self.lis = [0]*1000001
                
    def add(self, key: int) -> None:
        self.lis[key] = 1

    def remove(self, key: int) -> None:
        self.lis[key] = 0
        

    def contains(self, key: int) -> bool:
        if(self.lis[key]):
            return True
        return False

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)