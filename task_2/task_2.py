import sys
import json 
import math


def ellipse(path_ellipse):
    with open(path_ellipse, 'r', encoding='utf-8') as f:
        ellipse = [tuple(int(x) for x in line.split()) for line in f if line.split()]
    return ellipse

def dot(path_dot):
    with open(path_dot, 'r', encoding='utf-8') as f:
        points = [tuple(int(x) for x in line.split()) for line in f if line.split()]
    return points

def main():   
    try:
        path_ellipse, path_dot = map(str, sys.argv[1:3])
    except ValueError as e: 
        print(f"Ошибка: {e}")
    
        
    cx, cy = ellipse(path_ellipse)[0]
    a, b = ellipse(path_ellipse)[1]
    
    points = dot(path_dot)
    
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