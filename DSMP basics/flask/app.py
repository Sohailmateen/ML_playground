from flask import Flask,render_template,request,redirect,session
from functools import wraps
from db import Database
import api

app = Flask(__name__)
app.secret_key = "your_secret_key_here"
dbo = Database()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration',methods=['post'])
def perform_registeration():
    name = request.form.get('user_name')
    email = request.form.get('user_email')
    password = request.form.get('user_password')
    
    response = dbo.insert(name,email,password)
    
    if response:
        return render_template('login.html',message='Registration successful!')
    else:
        return render_template('register.html',message='Email already exists')

@app.route('/perform_login',methods=['post'])
def perform_login():
    email = request.form.get('user_email')
    password = request.form.get('user_password')
    
    response = dbo.search(email,password)

    if response:
        session['logged_in'] = 1
        return redirect('/profile')
    else:
        return render_template('login.html',message='incorrect email/password')
    
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # if 'user_email' not in session:
        if session.get('logged_in') != 1:
            return redirect('/')
        return f(*args, **kwargs)
    return decorated_function
    
@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')


@app.route('/ner')
@login_required
def ner():
    return render_template('ner.html')
    

@app.route('/perform_ner',methods=['post'])
@login_required
def perform_ner():
    text = request.form.get('ner_text')
    response = api.ner(text)
    print(response)
    return "something"
    
@app.route('/logout')
@login_required
def logout():
    session.clear()
    return redirect('/')

app.run(debug=True)