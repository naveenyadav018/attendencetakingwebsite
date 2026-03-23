from flask import Flask ,request, render_template, redirect, url_for , session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "secret123"
# #=======Make a data base for attendence===========
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
   id = db.Column(db.Integer, primary_key=True)
   username = db.Column(db.String(100))
   password = db.Column(db.String(100))

#===============database for Student name================
class Studentname(db.Model):
   

   id= db.Column(db.Integer, primary_key=True)
   first_name = db.Column(db.String(50))
   last_name = db.Column(db.String(50))

with app.app_context():
    db.create_all()


#============Temprary in-memory storage======

# users={}


#=====================Home=====================================

@app.route("/")
def index():
    return render_template('index.html')

#==================Regster================================

@app.route("/regster", methods=['GET' ,'POST'])
def Regster():
    if request.method =='POST':
     username =request.form['username']
     password =request.form['password']

     existing_user=User.query.filter_by(username=username).first()

     if existing_user:
        session['user']= username
        return "user allready exists "
    
     new_user = User(username=username, password=password)
     db.session.add(new_user)
     db.session.commit()
     return redirect (url_for('Login'))
    return render_template('register.html')


#====================Login================================
@app.route("/login", methods=['GET' ,'POST'])
def Login():
    if request.method=='POST':
        username =request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username,password=password).first()
       
        if user:
         session['user']= username
         return redirect(url_for('Dashboard'))
        else:
          return "Invalid details"
    return render_template('login.html')

#===============add student===============================
@app.route("/add_student",methods=['GET' , 'POST'])
def Add_Student():
   if request.method=='POST':
      first_name = request.form['first_name']
      last_name = request.form['last_name']

      new_students = Studentname(first_name=first_name,last_name=last_name)

      db.session.add(new_students)
      db.session.commit()

   students=Studentname.query.all()
   return render_template('addstudent.html',students=students)

#==================dashboard================================

@app.route("/dashboard", methods=['GET' ,'POST'])
def Dashboard():
  students=Studentname.query.all()
  return render_template('dashboard.html',students=students)
  

#==============================UPDATE=======================================

@app.route("/update/<int:id>", methods=['GET','POST'])
def update_student(id):
   if request.method=='POST':
      first_name = request.form['first_name']
      last_name = request.form['last_name']
      
      new_students = Studentname.query.filter_by(id=id).first()

      new_students.first_name =(first_name)
      new_students.last_name = (last_name)
      db.session.add(new_students)
      db.session.commit()
      return redirect("/dashboard")
   
   new_students= Studentname.query.filter_by(id=id).first()
   return render_template('update.html', new_students=new_students)

#==================================delete===========================
@app.route('/delete/<int:id>')
def delete(id):
    new_students = Studentname.query.filter_by(id=id).first()
    db.session.delete(new_students)
    db.session.commit()
    return redirect("/dashboard")

#===========================================================================

if __name__ == "__main__":
    app.run(debug=True)
