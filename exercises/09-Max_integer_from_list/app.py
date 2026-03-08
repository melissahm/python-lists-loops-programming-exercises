my_list = [43,23,6,87,43,1,4,6,3,67,8,3445,3,7,5435,63,346,3,456,734,6,34]

# Your code here
def max_integer(num):
    maximo=num[0]
    for i in num:
        if i >maximo:
           maximo=i
    return maximo
print(max_integer(my_list))