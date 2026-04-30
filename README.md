#  Sistema de Orçamentos

Aplicação web desenvolvida com Python + Flask para gerenciamento de orçamentos com geração de PDF.
---

#  Funcionalidades

* Criar orçamentos
* Editar orçamentos
* Excluir orçamentos
* Gerar PDF
* Interface responsiva
---

# Tecnologias

* Python
* Flask
* SQLite
* HTML
* CSS
* ReportLab
---

# 🗂 Estrutura do Projeto

orcamento-app/
│
├── app.py
├── database.db
├── requirements.txt
├── Procfile
│
├── templates/
│   ├── index.html
│   ├── criar_orcamento.html
│   ├── editar_orcamento.html
│   └── lista_orcamentos.html
│
├── static/
│   └── style.css
⚙️ Como rodar
git clone https://github.com/franciscolourencao2007/orcamento-app.git
cd orcamento-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
---

## 📸 Preview
## 📸 Preview

### 🏠 Tela Inicial
![Home](./prints/home.png)

### ➕ Criar Orçamento
![Criar](./prints/criar.png)

### 📋 Lista de Orçamentos
![Lista](./prints/lista.png)

### 📄 PDF Gerado
![PDF](./prints/pdf.png)
