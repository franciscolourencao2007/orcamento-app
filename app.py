from flask import Flask, render_template, request, redirect, send_file
import sqlite3
from reportlab.pdfgen import canvas

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orcamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT,
            servico TEXT,
            valor REAL
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/criar', methods=['GET', 'POST'])
def criar():
    if request.method == 'POST':
        cliente = request.form['cliente']
        servico = request.form['servico']
        valor = request.form['valor']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO orcamentos (cliente, servico, valor) VALUES (?, ?, ?)",
            (cliente, servico, valor)
        )

        conn.commit()
        conn.close()

        return redirect('/lista')

    return render_template('criar_orcamento.html')

@app.route('/lista')
def lista():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orcamentos")
    orcamentos = cursor.fetchall()

    conn.close()

    return render_template('lista_orcamentos.html', orcamentos=orcamentos)

@app.route('/deletar/<int:id>')
def deletar(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM orcamentos WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect('/lista')

@app.route('/pdf/<int:id>')
def gerar_pdf(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orcamentos WHERE id = ?", (id,))
    orcamento = cursor.fetchone()

    conn.close()

    file_name = f"orcamento_{id}.pdf"
    c = canvas.Canvas(file_name)

    c.drawString(100, 750, "ORÇAMENTO")
    c.drawString(100, 700, f"Cliente: {orcamento[1]}")
    c.drawString(100, 680, f"Serviço: {orcamento[2]}")
    c.drawString(100, 660, f"Valor: R$ {orcamento[3]}")

    c.save()

    return send_file(file_name, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)