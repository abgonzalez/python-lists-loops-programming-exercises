all_names = ["Romario", "Boby", "Roosevelt", "Emiliy", "Michael", "Greta", "Patricia", "Danzalee"]

# Your code here
def remove_names_not_R(names):
    return names[0] =='R'

resulting_names= list(filter(remove_names_not_R, all_names))
print(resulting_names)




