import os
from flask import Flask, render_template, url_for
from urllib.parse import unquote

app = Flask(__name__)

# Diretório correto
DASHBOARD_DIR = os.path.join(app.static_folder, "dashboards")

if not os.path.exists(DASHBOARD_DIR):
    print(f"Erro: O diretório '{DASHBOARD_DIR}' não existe.")
    exit(1)

# Debug: Listar os arquivos
arquivos = os.listdir(DASHBOARD_DIR)
print(f"Arquivos encontrados: {arquivos}")

dashboards = {}
for pdf in arquivos:
    if pdf.endswith(".pdf"):
        dashboards[pdf] = f"dashboards/{pdf}"

print("Dashboards carregados:", dashboards)

@app.route("/")
def index():
    return render_template("index.html", dashboards=dashboards)


@app.route("/dashboard/<path:dashboard>")
def show_dashboard(dashboard):
    dashboard = unquote(dashboard)  # Decodifica espaços e caracteres especiais
    if dashboard in dashboards:
        pdf_url = url_for('static', filename=dashboards[dashboard])
        return render_template("view_pdf.html", pdf_url=pdf_url, nome_dashboard=dashboard)

    print(f"Erro: Dashboard '{dashboard}' não encontrado.")  # Debug
    return "<h1>Dashboard não encontrado</h1>", 404

if __name__ == "__main__":
    app.run(debug=True)
