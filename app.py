from flask import Flask, render_template, request, redirect, send_file
import sqlite3
from reportlab.pdfgen import canvas

app = Flask(__name__)

# ------------------------
# BANCO DE DADOS
# ------------------------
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

# ------------------------
# ROTAS
# ------------------------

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

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        cliente = request.form['cliente']
        servico = request.form['servico']
        valor = request.form['valor']

        cursor.execute("""
            UPDATE orcamentos
            SET cliente = ?, servico = ?, valor = ?
            WHERE id = ?
        """, (cliente, servico, valor, id))

        conn.commit()
        conn.close()

        return redirect('/lista')

    cursor.execute("SELECT * FROM orcamentos WHERE id = ?", (id,))
    orcamento = cursor.fetchone()

    conn.close()

    return render_template('editar_orcamento.html', o=orcamento)

# ------------------------
# GERAR PDF (MELHORADO)
# ------------------------

@app.route('/pdf/<int:id>')
def gerar_pdf(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orcamentos WHERE id = ?", (id,))
    o = cursor.fetchone()

    conn.close()

    file_name = f"orcamento_{id}.pdf"
    c = canvas.Canvas(file_name)

    # TÍTULO
    c.setFont("Helvetica-Bold", 18)
    c.drawString(100, 750, "ORÇAMENTO")

    # CONTEÚDO
    c.setFont("Helvetica", 12)
    c.drawString(100, 710, f"Cliente: {o[1]}")
    c.drawString(100, 690, f"Serviço: {o[2]}")
    c.drawString(100, 670, f"Valor: R$ {float(o[3]):.2f}")

    # RODAPÉ
    c.drawString(100, 630, "Obrigado pela preferência!")

    c.save()

    return send_file(file_name, as_attachment=True)

# ------------------------
# RODAR APP
# ------------------------

if __name__ == '__main__':
    app.run(debug=True)