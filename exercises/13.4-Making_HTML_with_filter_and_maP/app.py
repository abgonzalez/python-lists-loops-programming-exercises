all_colors = [
	{"label": 'Red', "sexy": True},
	{"label": 'Pink', "sexy": False},
	{"label": 'Orange', "sexy": True},
	{"label": 'Brown', "sexy": False},
	{"label": 'Pink', "sexy": True},
	{"label": 'Violet', "sexy": True},
	{"label": 'Purple', "sexy": False},
]

# Your code here
#['<li>Red</li>', '<li>Orange</li>', '<li>Pink</li>', '<li>Violet</li>']
def filter_colors(color):
	return True if color['sexy'] else False

def generate_li(color):
	return f"<li>{color['label']}</li>"

print(list(map(generate_li, filter(filter_colors, all_colors))))

