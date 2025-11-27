def isCorrectRect(x: tuple,y: tuple):
    if len(x) == 2 and len(y) == 2 and x[0] < y[0] and x[1] < y[1]:
        return True
    else:
        return False
    
def isCollisionRect():