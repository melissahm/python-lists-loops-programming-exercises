incoming_ajax_data = [
    { "name": 'Mario', "last_name": 'Montes' },
    { "name": 'Joe', "last_name": 'Biden' },
    { "name": 'Bill', "last_name": 'Clon' },
    { "name": 'Hilary', "last_name": 'Mccafee' },
    { "name": 'Bobby', "last_name": 'Mc birth' }
]

def format_person(person):
    return person["name"] + " " + person["last_name"]
def data_transformer(lista):
    return list(map(format_person,lista))
print(data_transformer(incoming_ajax_data))
                