nome = input("Informe seu nome: ")
idade = input("Informe sua idade: ")

with open("input_data.txt","w",encoding="utf-8") as f:
    f.write(f"Nome: {nome}\n")
    f.write(f"Idade: {idade}\n")