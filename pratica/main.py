import csv

with open("pratica/alunos.csv","w",encoding="utf-8",newline="") as f:
    csv_escritor = csv.writer(f)
    csv_escritor.writerow(["Alunos","Notas"])
    csv_escritor.writerow(["Juan",7])
    csv_escritor.writerow(["Maria",9])
    csv_escritor.writerow(["Matheus",4])
    csv_escritor.writerow(["Rafa",2])
    csv_escritor.writerow(["Gandalf",8])

with open("pratica/alunos.csv","r",encoding="utf-8",newline="") as f:
    csv_leitor = csv.reader(f)
    cabecalho = next(csv_leitor)
    print("Alunos com nota maior que 7: ")
    for linha in csv_leitor:
        if int(linha[1])>=7:
            print(linha[0])