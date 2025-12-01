#Kisel Artyom
import collision as col
print("Вычисление площади пересечения многих треугольников".center(60,'-'))
c = [[(1,1),(3,3)], [(2,2),(4,4)],[(3,2),(5,5)]]
print(c, " - передаваемое значение")
print("Значение - ",col.IntersectionAreaMultiRect(c),'\n')

print("Проверка на корректность".center(60,'-'))
a = [(2,4),(3,7)]
print(a, " - передаваемое значение")
print("Значение - ",col.isCorrectRect(c),'\n')

print("Проверка на корректность".center(60,'-'))
b = [(2,5),(10,9)]
print(a,b, " - передаваемые значения")
print("Значение - ",col.isCollisionRect(b,a),'\n')

print("Вычисление площади пересечения 2 треугольников".center(60,'-'))
b = [(2,5),(10,9)]
print(a,b, " - передаваемые значения")
print("Значение - ",col.intersectionAreaRect(b,a),'\n')