from flask import Flask, render_template, request, redirect, url_for, flash
import json, requests

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

@app.route('/')
def masukkeindeks():
    alamatserver_ms1_dba = "http://localhost:5051/cars"
    datas_dba = requests.get(alamatserver_ms1_dba)
    rows_dba = json.loads(datas_dba.text)

    alamatserver_ms3_dbb = "http://localhost:5053/cars"
    datas_dbb = requests.get(alamatserver_ms3_dbb)
    rows_dbb = json.loads(datas_dbb.text)

    return render_template('index.html', rows_dba=rows_dba, rows_dbb=rows_dbb)

@app.route('/ms1')
def ms1():
    servermana='MS1'
    alamatserver = "http://localhost:5051/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows, servermana=servermana, DB='DB-A')

@app.route('/ms2')
def ms2():
    servermana='MS2'
    alamatserver = "http://localhost:5052/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows, servermana=servermana, DB='DB-A')
    
@app.route('/ms3')
def ms3():
    servermana='MS3'
    alamatserver = "http://localhost:5053/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows, servermana=servermana, DB='DB-B')

# ==================== CREATE ROUTES ====================
@app.route('/createcar/<ms>')
def createcar(ms):
    try:
        return render_template('createcar.html', servermana=ms)
    except:
        ms = 'MS1'
        return render_template('createcar.html', servermana=ms)

@app.route('/createcarsave_ms1', methods=['GET','POST'])
def createcarsave_ms1():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS1"

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = "http://localhost:5051/cars/"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil ditambahkan ke MS1!', 'success')
    return redirect(url_for('ms1'))

@app.route('/createcarsave_ms2', methods=['GET','POST'])
def createcarsave_ms2():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS2"

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = "http://localhost:5052/cars/"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil ditambahkan ke MS2!', 'success')
    return redirect(url_for('ms2'))

@app.route('/createcarsave_ms3', methods=['GET','POST'])
def createcarsave_ms3():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS3"

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = "http://localhost:5053/cars/"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil ditambahkan ke MS3!', 'success')
    return redirect(url_for('ms3'))

# ==================== READ ROUTES ====================
@app.route('/readcar/<ms>')
def readcar(ms):
    if ms in ['MS1','MS2']:
        alamatserver = "http://localhost:5051/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-A')
    elif ms in ['MS3']:
        alamatserver = "http://localhost:5053/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-B')

# ==================== UPDATE ROUTES ====================
@app.route('/updatecar/<ms>')
def updatecar(ms):
    if ms in ['MS1', 'MS2']:
        alamatserver = "http://localhost:5051/cars"
        db_name = 'DB-A'
    elif ms == 'MS3':
        alamatserver = "http://localhost:5053/cars"
        db_name = 'DB-B'
    
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('updatecar.html', rows=rows, servermana=ms, DB=db_name)

@app.route('/editcar/<ms>/<int:car_id>')
def editcar(ms, car_id):
    if ms in ['MS1', 'MS2']:
        port = '5051' if ms == 'MS1' else '5052'
        db_name = 'DB-A'
    elif ms == 'MS3':
        port = '5053'
        db_name = 'DB-B'
    
    alamatserver = f"http://localhost:{port}/cars/{car_id}"
    datas = requests.get(alamatserver)
    car = json.loads(datas.text)
    
    return render_template('editcar.html', car=car, servermana=ms, DB=db_name)

@app.route('/updatecarsave_ms1/<int:car_id>', methods=['POST'])
def updatecarsave_ms1(car_id):
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = request.form['carDesc']

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = f"http://localhost:5051/cars/{car_id}"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    updatedata = requests.put(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil diupdate di MS1!', 'success')
    return redirect(url_for('ms1'))

@app.route('/updatecarsave_ms2/<int:car_id>', methods=['POST'])
def updatecarsave_ms2(car_id):
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = request.form['carDesc']

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = f"http://localhost:5052/cars/{car_id}"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    updatedata = requests.put(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil diupdate di MS2!', 'success')
    return redirect(url_for('ms2'))

@app.route('/updatecarsave_ms3/<int:car_id>', methods=['POST'])
def updatecarsave_ms3(car_id):
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = request.form['carDesc']

    datacar = {
        "carname": fName,
        "carbrand": fBrand, 
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    
    datacar_json = json.dumps(datacar)
    alamatserver = f"http://localhost:5053/cars/{car_id}"
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}
    updatedata = requests.put(alamatserver, data=datacar_json, headers=headers)

    flash('Data berhasil diupdate di MS3!', 'success')
    return redirect(url_for('ms3'))

# ==================== DELETE ROUTES ====================
@app.route('/deletecar/<ms>')
def deletecar(ms):
    if ms in ['MS1', 'MS2']:
        alamatserver = "http://localhost:5051/cars"
        db_name = 'DB-A'
    elif ms == 'MS3':
        alamatserver = "http://localhost:5053/cars"
        db_name = 'DB-B'
    
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('deletecar.html', rows=rows, servermana=ms, DB=db_name)

@app.route('/deletecarconfirm/<ms>/<int:car_id>')
def deletecarconfirm(ms, car_id):
    if ms == 'MS1':
        port = '5051'
    elif ms == 'MS2':
        port = '5052'
    elif ms == 'MS3':
        port = '5053'
    
    alamatserver = f"http://localhost:{port}/cars/{car_id}"
    requests.delete(alamatserver)
    
    flash('Data berhasil dihapus!', 'success')
    
    if ms == 'MS1':
        return redirect(url_for('ms1'))
    elif ms == 'MS2':
        return redirect(url_for('ms2'))
    elif ms == 'MS3':
        return redirect(url_for('ms3'))

# ==================== SEARCH ROUTES ====================
@app.route('/searchcar/<ms>', methods=['GET', 'POST'])
def searchcar(ms):
    if ms in ['MS1', 'MS2']:
        port = '5051'
        db_name = 'DB-A'
    elif ms == 'MS3':
        port = '5053'
        db_name = 'DB-B'
    
    if request.method == 'POST':
        keyword = request.form.get('keyword', '')
        alamatserver = f"http://localhost:{port}/cars/search?keyword={keyword}"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('searchcar.html', rows=rows, servermana=ms, DB=db_name, keyword=keyword)
    
    return render_template('searchcar.html', rows=[], servermana=ms, DB=db_name, keyword='')

if __name__ == '__main__':
    app.run(
        host = '0.0.0.0',
        debug = 'True'
    )