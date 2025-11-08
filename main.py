import psycopg2
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

def db_conn():
    conn = psycopg2.connect(database="loja_veiculos", host="localhost", user="postgres", password="1523", port="5432")
    return conn

@app.route('/')
def index():
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM VEICULOS ORDER BY ID ASC''')
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('home.html', data=data)

@app.route('/create', methods=['POST'])
def create():
    conn =db_conn()
    cursor = conn.cursor()
    placa = request.form['placa']
    modelo = request.form['modelo']
    cor = request.form['cor']
    ano = request.form['ano']
    valor_avista = request.form['valor_avista']
    vendedor = request.form['vendedor']

    cursor.execute(
        '''INSERT INTO veiculos (placa, modelo, cor, ano, valor_avista, vendedor)
        VALUES (%s, %s, %s, %s, %s, %s)''',
        (placa, modelo, cor, ano, valor_avista, vendedor)
    )   
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('index'))



app.run()