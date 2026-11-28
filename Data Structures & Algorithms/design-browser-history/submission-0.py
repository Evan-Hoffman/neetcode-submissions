class ListNode:
    def __init__(self, url = "", prev = None, next = None):
        self.prev = prev
        self.next = next
        self.url = url

class BrowserHistory:
    ## neetcode -> 
    def __init__(self, homepage: str):
        self.cur = ListNode(homepage, None, None)
        
    def visit(self, url: str) -> None:
        self.cur.next = ListNode(url, self.cur, None)
        self.cur = self.cur.next
        

    def back(self, steps: int) -> str:
        while self.cur.prev and steps:
            self.cur = self.cur.prev
            steps -= 1
        
        return self.cur.url
        

    def forward(self, steps: int) -> str:
        while self.cur.next and steps:
            self.cur = self.cur.next
            steps -=1
        
        return self.cur.url
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)