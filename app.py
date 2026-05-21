from flask import Flask, render_template, request, redirect, session, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'secretkey'

# =========================
# MYSQL CONFIGURATION
# =========================

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Aqib@00786'
app.config['MYSQL_DB'] = 'healthcare_system'

mysql = MySQL(app)

# =========================
# LOGIN
# =========================

@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=%s",
            [username]
        )

        user = cur.fetchone()

        if user and user[2] == password:

            session['username'] = user[1]

            return redirect('/dashboard')

        else:
            flash('Invalid Username or Password')

    return render_template('login.html')


# =========================
# DASHBOARD
# =========================

@app.route('/dashboard')
def dashboard():

    if 'username' not in session:
        return redirect('/')

    return render_template('dashboard.html')


# =========================
# ADD PATIENT
# =========================

@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():

    if 'username' not in session:
        return redirect('/')

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']
        doctor = request.form['doctor']
        prescription = request.form['prescription']

        cur = mysql.connection.cursor()

        cur.execute("""
        INSERT INTO patients
        (name, age, gender, disease, doctor, prescription)
        VALUES(%s,%s,%s,%s,%s,%s)
        """, (
            name,
            age,
            gender,
            disease,
            doctor,
            prescription
        ))

        mysql.connection.commit()

        flash('Patient Added Successfully')

        return redirect('/patients')

    return render_template('add_patient.html')


# =========================
# VIEW PATIENTS
# =========================

@app.route('/patients')
def patients():

    if 'username' not in session:
        return redirect('/')

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM patients")

    data = cur.fetchall()

    return render_template(
        'patients.html',
        patients=data
    )


# =========================
# DELETE PATIENT
# =========================

@app.route('/delete/<string:id>')
def delete(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM patients WHERE id=%s",
        [id]
    )

    mysql.connection.commit()

    flash('Patient Deleted Successfully')

    return redirect('/patients')


# =========================
# ADD DOCTOR
# =========================

@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():

    if 'username' not in session:
        return redirect('/')

    if request.method == 'POST':

        doctor_name = request.form['doctor_name']
        specialization = request.form['specialization']
        experience = request.form['experience']
        contact = request.form['contact']
        email = request.form['email']

        cur = mysql.connection.cursor()

        cur.execute("""
        INSERT INTO doctors
        (doctor_name, specialization, experience, contact, email)
        VALUES(%s,%s,%s,%s,%s)
        """, (
            doctor_name,
            specialization,
            experience,
            contact,
            email
        ))

        mysql.connection.commit()

        flash('Doctor Added Successfully')

        return redirect('/view_doctors')

    return render_template('add_doctor.html')


# =========================
# VIEW DOCTORS
# =========================

@app.route('/view_doctors')
def view_doctors():

    if 'username' not in session:
        return redirect('/')

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM doctors")

    data = cur.fetchall()

    return render_template(
        'view_doctors.html',
        doctors=data
    )


# =========================
# ADD USER
# =========================

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():

    if 'username' not in session:
        return redirect('/')

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']
        role = request.form['role']

        cur = mysql.connection.cursor()

        cur.execute("""
        INSERT INTO users(username,password,role)
        VALUES(%s,%s,%s)
        """, (
            username,
            password,
            role
        ))

        mysql.connection.commit()

        flash('User Added Successfully')

        return redirect('/users')

    return render_template('add_user.html')


# =========================
# VIEW USERS
# =========================

@app.route('/users')
def users():

    if 'username' not in session:
        return redirect('/')

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM users")

    data = cur.fetchall()

    return render_template(
        'users.html',
        users=data
    )


# =========================
# LOGOUT
# =========================

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)