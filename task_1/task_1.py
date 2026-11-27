import sys
   
def is_natural(x):
    return not(isinstance(x, int) and not isinstance(x, bool) and x > 0)

def get_path(n,m):
    if is_natural(n):
        raise ValueError(f"Неподходящее значение {n}")
    
    if is_natural(m):
        raise ValueError(f"Неподходящее значение {m}")
    
    path = [1]
    current = 1
    while True:
        current = (current + m - 2) % n + 1
        if current == 1:
            break
        path.append(current)
    return path

def main():
    # принимаем 4 аргумента для 2 масивов
    try:
        n1, m1, n2, m2 = map(int, sys.argv[1:5])
    except ValueError as e: 
        print(f"Ошибка: {e}")

    path1 = get_path(n1, m1)
    path2 = get_path(n2, m2)

    print("".join(map(str, path1 + path2)))

if __name__ == "__main__":
    main()