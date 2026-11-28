class BrowserHistory:
    def __init__(self, homepage: str):
        self.history = [homepage]
        self.cur = 0
        self.end = 0
        
    def visit(self, url: str) -> None:
        if self.cur == self.end:
            self.history.append(url)
            
        
        else:
            self.end = self.cur
            self.history[self.cur + 1] = url
        
        self.end = self.cur + 1
        self.cur = self.end
        
    def back(self, steps: int) -> str:
        if steps > self.cur:
            self.cur = 0
            
        else:
            self.cur = self.cur - steps
        
        return self.history[self.cur]


    def forward(self, steps: int) -> str:
        if steps > self.end - self.cur:
            self.cur = self.end
            
        else:
            self.cur = self.cur + steps
        
        return self.history[self.cur]


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)