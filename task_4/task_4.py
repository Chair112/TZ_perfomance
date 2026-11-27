import statistics

numbers = [3, 1, 4, 1, 2]
mediana = statistics.median(numbers)
sum = 0
for num in numbers:
    sum += abs(mediana - num)
    if sum > 20:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
        break
else:
    print(sum)

