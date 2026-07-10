with open("dados.txt","w",encoding="utf-8") as f:
    f.write("Olá mundo")

with open("dados.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

with open("dados.txt","a",encoding="utf-8") as f:
    f.write("\nÚltima linha")