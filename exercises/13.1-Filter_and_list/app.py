all_names = ["Romario", "Boby", "Roosevelt", "Emiliy", "Michael", "Greta", "Patricia", "Danzalee"]

# Your code here
def funcion(lista):
    return lista[0]=="R"
resulting_names=list(filter(funcion,all_names))
print(resulting_names)




