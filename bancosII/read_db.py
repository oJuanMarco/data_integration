import sqlite3

conn = sqlite3.connect("bancosII/escola.db")
cursor = conn.cursor()

# cursor.execute(
#     """
#         SELECT * FROM estudantes
#     """
# )#select para consultar banco e * pra pegar todas as ocorrências

cursor.execute(
    """
        SELECT * FROM disciplinas
    """
)

conn.commit()

disciplinas = cursor.fetchall() #salva tudo que achou na execute na variável

for disciplina in disciplinas:
    print(disciplina)

conn.close()