my_list = [42, True, "towel", [2,1], 'hello', 34.4, {"name": "juan"}]

# Your code here
new_list=[]
for item in my_list:
    if isinstance(item, list) or isinstance(item, dict):
        new_list.append(item)
print(new_list)

