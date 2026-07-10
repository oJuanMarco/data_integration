import csv

with open("dados.csv","w",encoding='utf-8',newline="") as f:
    escritor = csv.writer(f)
    escritor.writerow(["nome","idade"])
    escritor.writerow(["Ana",32])

with open ("dados.csv","r",encoding='utf-8',newline="") as f:
    leitor = csv.reader(f)
    for linha in leitor:
        print(linha)