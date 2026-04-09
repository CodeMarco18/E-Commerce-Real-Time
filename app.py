from flask import Flask, render_template_string, request, jsonify
import csv
import io

app = Flask(__name__)

db = [
    {"id": "1", "nombre": "Laptop Gaming", "stock": 14}
]

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    global db
    if request.method == 'POST':
        nuevo_stock = request.form.get('quantity')
        prod_id = request.form.get('prod_id')
        if nuevo_stock is not None:
            for p in db:
                if p['id'] == prod_id:
                    p['stock'] = int(nuevo_stock)
    
    return render_template_string('''
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
            <title>Panel de Administración</title>
        </head>
        <body class="bg-light container py-5">
            <div class="card shadow p-4 mb-4">
                <h2 class="text-primary">Panel Administrativo</h2>
                <hr>
                <h5>Carga Masiva de Productos</h5>
                <div class="input-group mb-3">
                    <input type="file" class="form-control" id="fileInput" accept=".csv">
                    <button type="button" class="btn btn-primary" id="btnSubir" onclick="subirCSV()">Subir CSV</button>
                </div>
                <div class="alert alert-success" id="msg" style="display:none;">Carga exitosa</div>
            </div>

            <div class="card shadow p-4">
                <h5>Inventario Actual</h5>
                <table class="table align-middle">
                    <thead class="table-dark">
                        <tr>
                            <th>ID</th>
                            <th>Producto</th>
                            <th>Cantidad</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for p in productos %}
                        <tr>
                            <td>{{ p.id }}</td>
                            <td>{{ p.nombre }}</td>
                            <td>
                                <form method="POST" class="d-flex gap-2">
                                    <input type="hidden" name="prod_id" value="{{ p.id }}">
                                    <input type="number" name="quantity" class="form-control" value="{{ p.stock }}">
                                    <button type="submit" class="btn btn-success">Guardar</button>
                                </form>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>

            <script>
                function subirCSV() {
                    const fileInput = document.getElementById('fileInput');
                    if (!fileInput.files[0]) return alert("Selecciona un archivo");
                    const formData = new FormData();
                    formData.append('file', fileInput.files[0]);

                    fetch('/api/upload', { method: 'POST', body: formData })
                        .then(res => res.json())
                        .then(data => {
                            document.getElementById('msg').style.display = 'block';
                            setTimeout(() => location.reload(), 1000);
                        });
                }
            </script>
        </body>
        </html>
    ''', productos=db)

@app.route('/api/upload', methods=['POST'])
def upload_api():
    global db
    file = request.files['file']
    if not file: return {"error": "No file"}, 400
    stream = io.StringIO(file.stream.read().decode("UTF8"), newline=None)
    csv_input = csv.DictReader(stream)
    db = [] 
    for row in csv_input:
        db.append({
            "id": row.get('id', '0'),
            "nombre": row.get('nombre', row.get('name', 'Producto')),
            "stock": int(row.get('stock', 0))
        })
    return jsonify({"message": "Carga exitosa"})

@app.route('/api/stock')
def get_stock_api():
    return jsonify(db)

@app.route('/store')
def store():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
            <title>Tienda Real-Time</title>
        </head>
        <body class="container py-5 bg-light">
            <h2 class="text-center mb-4 text-secondary">Storefront (Real-Time)</h2>
            <div id="productos-container" class="row g-4"></div>

            <script>
                function actualizarTienda() {
                    fetch('/api/stock')
                        .then(res => res.json())
                        .then(data => {
                            const container = document.getElementById('productos-container');
                            container.innerHTML = ''; 
                            data.forEach(p => {
                                const isAgotado = p.stock <= 0;
                                container.innerHTML += `
                                    <div class="col-md-4">
                                        <div class="card shadow-sm h-100 text-center">
                                            <div class="card-body">
                                                <h4 class="card-title">${p.nombre}</h4>
                                                <p class="fs-5 ${isAgotado ? 'text-danger' : 'text-success'} fw-bold">
                                                    ${isAgotado ? 'Sin Stock' : 'En Stock'}
                                                </p>
                                                <button id="prod-btn" 
                                                        class="btn w-100 ${isAgotado ? 'btn-danger' : 'btn-success'}"
                                                        ${isAgotado ? 'disabled' : ''}>
                                                    ${isAgotado ? 'Sin Stock' : 'Comprar'}
                                                </button>
                                            </div>
                                        </div>
                                    </div>
                                `;
                            });
                        });
                }
                setInterval(actualizarTienda, 2000);
                actualizarTienda();
            </script>
        </body>
        </html>
    ''')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)