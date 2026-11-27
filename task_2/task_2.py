import sys
import json 

def main():
    with open(sys.argv[2], 'r', encoding='utf-8') as f:
        points = json.load(f)
    
    # Проверяем каждую точку
    for x, y in points:
        value = ((x - cx) ** 2) / (a ** 2) + ((y - cy) ** 2) / (b ** 2)
        
        if math.isclose(value, 1.0, rel_tol=1e-9):
            print(0)
        elif value < 1.0:
            print(1)
        else:
            print(2)


if __name__ == "__main__":
    main()