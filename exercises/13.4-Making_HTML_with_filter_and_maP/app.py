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
def generate_li(item):
	item=item["label"]
	return "<li>"+str(item)+"</li>"

def filter_colors(valor):
	return valor["sexy"]==True

filtro=list(filter(filter_colors,all_colors))
print(list(map(generate_li,filtro)))