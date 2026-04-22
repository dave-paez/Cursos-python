numbers = {1:"uno",
           2:"dos",
           3:"tres"}
print(numbers[2])
information = {"nombre":"Dave"
               ,"apellido":"Paez"
               ,"altura":"1.78"
               ,"edad":"17"}
print(information)
del information["edad"]
print(information)
claves = information.keys()
print(claves)
# print(type(claves))
values = information.values()
print(values)
pairs = information.items()
print(pairs)
contacts = {"Dave": {"Apellido":"Paez"
               ,"Altura": 1.78
               ,"Edad": 17},
               "Juan": {"Apellido":"Mojica"
               ,"Altura": 1.72
               ,"Edad": 17}}
print(contacts["Juan"])