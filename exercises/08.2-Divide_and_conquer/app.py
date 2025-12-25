list_of_numbers = [4, 80, 85, 59, 37, 25, 5, 64, 66, 81, 20, 64, 41, 22, 76, 76, 55, 96, 2, 68]

# Your code here
def sort_odd_even(my_list):
    sorted_list=[]
    even=[]
    for item in my_list:
        if item %2 ==1:
            sorted_list.append(item)
        else:
            even.append(item)
    sorted_list.extend(even)
    return sorted_list

print(sort_odd_even(list_of_numbers))

