#tower of honoi

def towerofhonoi(n,A,B,C):
    if n==1:
        print("moves disk from source",A, " to destination",C)
        return
    towerofhonoi(n-1,A,C,B)
    towerofhonoi(n-1,A,B,C)
    towerofhonoi(n-1,B,A,C)

n=3
towerofhonoi(n,"A","B","C")
