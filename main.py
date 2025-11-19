import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def db_conn():
    conn = psycopg2.connect(
        database="loja_veiculos",
        host="localhost",
        user="postgres",
        password="sua_senha",
        port="5432"
    )
    return conn

def get_all():
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM veiculos ORDER BY id ASC")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

@app.route('/')
def view():
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM VEICULOS ORDER BY ID ASC''')
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('home.html', data=data, view_only=True)


@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        conn = db_conn()
        cursor = conn.cursor()
        modelo = request.form['modelo']
        placa = request.form['placa']
        cor = request.form['cor']
        ano = request.form['ano']
        valor_avista = request.form['valor_avista']
        valor_avista = valor_avista.replace('.', '').replace(',', '.')
        valor_avista = float(valor_avista)
        print(valor_avista)

        cursor.execute("SELECT id FROM veiculos WHERE placa = %s", (placa,))
        existe = cursor.fetchone()

        if existe:
            cursor.close()
            conn.close()
            return render_template(
                'cadrastro.html',
                erro="Esta placa já está cadastrada! Tente outra.",
                view_only=False
            )

        cursor.execute(
            '''INSERT INTO veiculos (placa, modelo, cor, ano, valor_avista)
               VALUES (%s, %s, %s, %s, %s)''',
            (placa, modelo, cor, ano, valor_avista)
        )

        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('view'))
    
    return render_template('cadrastro.html', view_only=False)

@app.route('/editar')
def editar():
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM VEICULOS ORDER BY ID ASC''')
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('editar.html', data=data, view_only=True)

@app.route('/update', methods=['POST'])
def update():
    conn = db_conn()
    cursor = conn.cursor()

    id = request.form['id']
    placa = request.form['placa']
    modelo = request.form['modelo']
    cor = request.form['cor']
    ano = request.form['ano']
    
    valor = request.form['valor']
    valor = valor.replace('.', '').replace(',', '.')
    valor = float(valor)

    cursor.execute("SELECT id FROM veiculos WHERE placa = %s AND id != %s", (placa, id))
    existe = cursor.fetchone()

    if existe:
        cursor.close()
        conn.close()
        return render_template(
            'editar.html',
            data=get_all(),
            erro="Esta placa já está cadastrada! Tente outra."
        )

    cursor.execute("""
        UPDATE veiculos 
        SET placa = %s, modelo = %s, cor = %s, ano = %s, valor_avista = %s
        WHERE id = %s
    """, (placa, modelo, cor, ano, valor, id))

    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('editar'))



@app.route('/simular/<int:id>', methods=['GET', 'POST'])
def simular(id):
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute('SELECT id, modelo, valor_avista FROM veiculos WHERE id = %s', (id,))
    veiculo = cursor.fetchone()
    cursor.close()
    conn.close()

    resultado = None

    if request.method == 'POST':
        print(request.form)
        valor = float(request.form['valor'])
        entrada = float(request.form['entrada'])
        pagamento = request.form['pagamento']     
        parcelas = int(request.form['parcelas'])
        if pagamento == 'financiamento':

            taxa = 4 / 100
            parcela = (valor-entrada) * (taxa * (1 + taxa)**parcelas) / ((1 + taxa)**parcelas - 1)
            total = parcela * parcelas

        elif pagamento == 'cartao':
            
            taxa = 2/100
            parcela = (valor-entrada) * (taxa * (1 + taxa)**parcelas) / ((1 + taxa)**parcelas - 1)
            total = parcela * parcelas

        resultado = {
            "parcela": round(parcela, 2),
            "total": round(total, 2),
            "parcelas": parcelas
        }
    return render_template('simulacao.html', veiculo=veiculo, resultado=resultado)


@app.route('/delete', methods=['POST'])
def delete():
    id = request.form['id']

    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM veiculos WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for('editar'))


if __name__ == '__main__':
    app.run(debug=True)
