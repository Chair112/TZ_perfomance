import statistics
import sys

def list_nums(path_list_nums: str) -> list:
    with open(path_list_nums, 'r', encoding='utf-8') as f_list_num:
        list_nums = [int(line.strip()) for line in f_list_num if line.strip()]
    return(list_nums)

def main():
    try:
        path_numbers = sys.argv[1]
    except ValueError as e: 
        print(f"Ошибка: {e}")
        
    numbers = list_nums(path_numbers)
    mediana = statistics.median(numbers)
    sum = 0
    for num in numbers:
        sum += abs(mediana - num)
        if sum > 20:
            print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
            break
    else:
        print(sum)
        
if __name__ == "__main__":
    main()

