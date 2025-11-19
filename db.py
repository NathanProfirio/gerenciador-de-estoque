import psycopg2

conn = psycopg2.connect(database="loja_veiculos", host="localhost", user="postgres", password="sua_senha", port="5432")
cursor = conn.cursor()

cursor.execute('''CREATE TABLE VEICULOS (id SERIAL PRIMARY KEY,
placa VARCHAR(10) NOT null UNIQUE,
modelo VARCHAR(50) NOT null,
cor VARCHAR(30),
ano INT not null,
valor_avista DECIMAL (10, 2);''')
cursor.execute('''INSERT INTO veiculos (modelo) VALUES ('uno'),('argos'),('onix');''')

conn.commit()
cursor.close()
conn.close()