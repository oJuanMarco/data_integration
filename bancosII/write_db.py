import sqlite3

conn = sqlite3.connect("bancosII/escola.db")
cursor = conn.cursor()

# cursor.execute(
#     """
#         INSERT INTO estudantes(nome,idade) \
#         VALUES (?, ?) 
#     """,
#     ("Joana",16)
# )#A importancia dos (?, ?) é de seletizar as informações que irão para o banco

cursor.execute(
    """
        INSERT INTO disciplinas(
            estudante_id, nome_disciplina
        ) VALUES (?,?)
    """,
    (1, "Matemática")
)

conn.commit()
conn.close()