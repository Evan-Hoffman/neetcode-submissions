class ListNode:

    def __init__(self, key = None, val = None, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.least = ListNode()
        self.most = ListNode()
        self.least.next = self.most
        self.most.prev = self.least
        self.capacity = capacity
        self.keyToNode = {}
        

    def get(self, key: int) -> int:
        if key in self.keyToNode:
            self.__unlink__(self.keyToNode[key])
            self.__mark_used__(self.keyToNode[key])
            return self.keyToNode[key].val
        
        return -1

        

    def put(self, key: int, value: int) -> None:
        if key not in self.keyToNode:
            if len(self.keyToNode) == self.capacity:
                toEvict = self.least.next
                self.keyToNode.pop(toEvict.key)
                self.least.next = self.least.next.next
                self.least.next.prev = self.least
            
            self.keyToNode[key] = ListNode(key, value, None, None)
        
        else:
            self.__unlink__(self.keyToNode[key])
            self.keyToNode[key].val = value
    
        self.__mark_used__(self.keyToNode[key])
    
    def __unlink__(self, node:ListNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def __mark_used__(self, node: ListNode) -> None:
        temp = self.most.prev
        self.most.prev.next = node
        self.most.prev = node
        node.next = self.most
        node.prev = temp

        
