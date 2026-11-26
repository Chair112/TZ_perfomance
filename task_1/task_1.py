n=5 + 1 # заменить 6 и 3 на приём параметра
m=4
num_list = [i for i in range(1,n)]
new_list = num_list[0:m]
"""while True:
    current = 0
    next = num_list[(current + m -1) % n]"""
    
def get_path():
    current = num_list[1]
    next = current + m - 1

print(new_list)