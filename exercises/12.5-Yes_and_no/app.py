the_bools = [0,1,0,0,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,1]

# Your code here
new_list=[]
def translate(value):
    return 'wiki' if value==1 else 'woko'
new_list=list(map(translate, the_bools))
print(new_list)

