# listas
filmes = ["Star Wars","Harry Potter","Obssession","Gremlins"]
filmes.insert(0,"Guerra mundial Z")
filmes.append("500 dias com ela")
print(filmes)

# tuplas
t = 123,345,56
print(type(t))

v = t,filmes
print(v)

datas = 2018,2023,2010,2025,2015,2025
print(datas)

# dicionarios
diretores = {
    "Star wars":"George Lucas",
    "Gremlins":"Joe Dante"
}

diretores["Star wars"] = "Jordan Peterson"
diretores["Harry Potter"] = "Chris Columbus"

print(diretores)

# iteração
for i in filmes:
    print(i)

for k,i in diretores.items():
    print(k,i)