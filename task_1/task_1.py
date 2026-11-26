import sys
   
def get_path(n,m):
    path = [1]
    current = 1
    while True:
        current = (current + m - 2) % n + 1
        if current == 1:
            break
        path.append(current)
    return path

# принимаем 4 аргумента для 2 масивов
n1, m1, n2, m2 = map(int, sys.argv[1:5])

path1 = get_path(n1, m1)
path2 = get_path(n2, m2)
