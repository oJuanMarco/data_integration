import sqlite3

conn = sqlite3.connect("escola.db") #cria e conecta ou só conecta se já existir

cursor = conn.cursor() #executa comandos no banco

cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS estudantes(
            id INTEGER PRIMARY KEY,
            nome TEXT,
            idade INTEGER
        )
    """
)#cria tabelas ao executar função com comandos puros SQL

cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS disciplinas(
        id  INTEGER PRIMARY KEY,
        nome_disciplina TEXT,
        estudante_id INTEGER,
        FOREIGN KEY (estudante_id)\
            REFERENCES estudantes(id)
        )
    """
)

conn.commit()#Confirmar execução de alterações
conn.close()#Fechar conexão