sample_list = [45, 67, 87, 23, 5, 32, 60]

# Your code below
new_list=[]
for item in range(-1, -len(sample_list) -1, -1):
    new_list.append(sample_list[item])
print(sample_list)
print(new_list)