# Remember to import random function here
import random
my_list = [4, 5, 734, 43, 45]

# The magic goes below
new_list=[]

for i in range(10):
    new_list.append(random.randint(0,10))

new_list2=my_list+new_list
print(new_list2)