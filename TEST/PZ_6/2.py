# Дан целочисленный список размера n, 
# все элементы которого упорядочены (по возрастанию или по убыванию). Найти количество различных элементов в данном списке
import random

a = []
for i in range(10):
    a.append(random.randint(1, 10))

a.sort()
print(a)

count = 1
for i in range(1, len(a)):
    if a[i] != a[i - 1]:
        count += 1

print("Количество различных элементов:", count)
