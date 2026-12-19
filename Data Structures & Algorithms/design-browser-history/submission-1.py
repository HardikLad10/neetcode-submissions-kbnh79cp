"""
Firstly, we have to insure that the browser always starts at homepage

now, for each visits, we update our backHist with the curr url -> self.backHist.append(url)


for back(steps) -> we have to make sure that the frontHist, has the url for curr iteration, we can do this by popping from backHist
Since steps are in int, we need to run a while loop until the no of steps are 
guarenteed, we also have to check that len(self.backHist) >1 for each iter

we update self.frontHist.append(self.backHist.pop()), then dec step as well
finally return self.backHist[-1] -> since that has the most recent URL

----

//ly, to move front(steps), we pass logic in while loop as
while steps > 0 and self.front(true) -> if there is some front hist to return

the logic is similar here as well, append to backHist 
self.backHist.append(self.frontHist.pop()), dec steps

then return self.backHist[-1] -> since this has the most recent URL

In this way, we can return front and back in O(steps), effeciently,


Now, if we were to deviate and visit a new URL, just like real life, our forward 
history needs to be flushed, so basically in 
visit(url), after appending URL to backHist, we simply
-> self.frontHist = []
----------
dr 1: 
[hp, a , b , c], visit(d), front(1) -> update bH, return null
[hp, a , b , c], visit(d), back(2), front(1) -> update bH, b, c

"""

class BrowserHistory:

    def __init__(self, homepage: str):
        self.backHist = [homepage]
        self.frontHist = []

    def visit(self, url: str) -> None:
        self.backHist.append(url)
        self.frontHist = []

    def back(self, steps: int) -> str:
        while steps > 0 and len(self.backHist) > 1:
            self.frontHist.append(self.backHist.pop())
            steps -= 1
        return self.backHist[-1]


    def forward(self, steps: int) -> str:
        while steps > 0 and self.frontHist:
            self.backHist.append(self.frontHist.pop())
            steps -= 1
        return self.backHist[-1]



# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)