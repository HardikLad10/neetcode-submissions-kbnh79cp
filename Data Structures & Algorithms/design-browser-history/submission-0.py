class BrowserHistory:

    def __init__(self, homepage: str):
        self.backHist = [homepage] # always come back to homepage
        self.frontHist = [] 

    def visit(self, url: str) -> None:
        # in each visit, append url to backHist stack, and also flush front history
        self.backHist.append(url)
        self.frontHist = []

    def back(self, steps: int) -> str:
        while steps and len(self.backHist) > 1:
            self.frontHist.append(self.backHist.pop())
            steps -= 1
        return self.backHist[-1]
    def forward(self, steps: int) -> str:
        while steps and self.frontHist:
            self.backHist.append(self.frontHist.pop())
            steps -= 1
        return self.backHist[-1] 


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)