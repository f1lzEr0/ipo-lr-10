class RectCorrectError(Exception):
    def __str__(self):
        return "Один из треугольников некорректный"

def isCorrectRect(x):
    if len(x[0]) == 2 and len(x[1]) == 2 and x[0][0] < x[1][0] and x[0][1] < x[1][1]:
        return True
    else:
        return False

def isCollisionRect(x, y):
    if isCorrectRect(x) and isCorrectRect(y):
        if x[0][0] < y[1][0] or x[1][0] > y[0][0] or x[0][1] < y[1][1] or x[1][1] > y[0][1]:
            return True
        else:
            return False
    else: 
        raise RectCorrectError
    

    