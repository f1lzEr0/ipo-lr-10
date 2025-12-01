#KiselArtyom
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
        if not(x[1][0] < y[0][0] or x[0][0] > y[1][0] or x[1][1] < y[0][1] or x[0][1] > y[1][1]):
            return True
        else:
            return False
    else: 
        raise RectCorrectError
    
def intersectionAreaRect(x, y):
    if isCollisionRect(x,y):
        left = max(x[0][0], y[0][0])
        right = min(x[1][0], y[1][0])
        top = max(x[0][1], y[0][1])
        bottom = min(x[1][1], y[1][1])
        width = right - left
        height = bottom - top
        return width*height
    else:
        raise ValueError("Пересечения нет")
    
def IntersectionAreaMultiRect(a):
    count = 0
    sum = 0
    for rect in a:
        isCorrectRect(rect)
    for rect in a:
        count += 1
        for number in range(count, len(a)):
            try:
                sum += intersectionAreaRect(rect,a[number])
                count_error += 1
            except:
                pass
    return sum