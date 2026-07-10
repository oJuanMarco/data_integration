import json

dados = {"nome":"Ana","idade":32,"enderecos":["a","b"]}

# with open ("dados.json","w",encoding="utf-8") as f:
#     json.dump(dados,f)

with open ("dados.json","r", encoding="utf-8") as f:
    dados_lidos = json.load(f)
    print(dados_lidos)