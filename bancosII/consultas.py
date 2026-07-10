import sqlite3

conn = sqlite3.connect('bancosII/escola.db')
cursor = conn.cursor()

cursor.execute("""SELECT * FROM estudantes WHERE id = 1""")
estudante = cursor.fetchall()

print(estudante)

#com "join" / relacionamentos

cursor.execute("""SELECT estudantes.nome,disciplinas.nome_disciplinas 
               FROM disciplinas JOIN estudantes ON disciplinas.estudantes_id""")

print(cursor.fetchall())
