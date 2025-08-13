from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data sederhana (pakai list sebagai database sementara)
eskuls = []
acaras = []
anggotas = []
pesans = []

@app.route('/')
def index():
    return render_template('index.html', eskuls=eskuls, acaras=acaras, anggotas=anggotas, pesans=pesans)

@app.route('/add_eskul', methods=['POST'])
def add_eskul():
    nama = request.form.get('nama_eskul')
    if nama:
        eskuls.append(nama)
    return redirect(url_for('index'))

@app.route('/add_acara', methods=['POST'])
def add_acara():
    nama = request.form.get('nama_acara')
    if nama:
        acaras.append(nama)
    return redirect(url_for('index'))

@app.route('/add_anggota', methods=['POST'])
def add_anggota():
    nama = request.form.get('nama_anggota')
    if nama:
        anggotas.append(nama)
    return redirect(url_for('index'))

@app.route('/add_pesan', methods=['POST'])
def add_pesan():
    isi = request.form.get('isi_pesan')
    if isi:
        pesans.append(isi)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

