sample_list = [45, 67, 87, 23, 5, 32, 60]

# Your code below
new_list=[]

for i in range(len(sample_list)-1,-1,-1):
    new_list.append(sample_list[i])

print("Lista inicial: "+str(sample_list))
print("Lista final: "+str(new_list))