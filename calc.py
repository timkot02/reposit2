import module
print("Введи число")
a = int(input())
print("Введи второе число")
b = int(input())
print("Выбери действие")
c = input()
if c == '+':
    print(module.function(a,b))
elif c == '-':
    print(module.add(a,b))