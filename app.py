
from flask import Flask, render_template, request, redirect, url_for
from flask_migrate import Migrate
from models import db, Users, Details
from flask import jsonify

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:root@localhost/college_feedback"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)


@app.route('/', methods=['GET', 'POST'])
def login():
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = Users.query.filter_by(username=username, password=password).first()

        if user:
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('student_page'))
        else  :
            return render_template(
                'login.html',
                error="Invalid username or password"
            )
        

    return render_template('login.html'   )





@app.route('/admin')
def admin_dashboard():
    dept = request.args.get('dept')
    year = request.args.get('year')

    query = Details.query   
    if dept:
        query = query.filter_by(dept=dept)

    if year:
        query = query.filter_by(year=year)

    feedbacks = query.all()  
    users = Users.query.all()

    return render_template(
        'admin.html',
        feedbacks=feedbacks,
        users=users
    )






@app.route('/delete_feedback/<int:id>')
def delete_feedback(id):
    feedback = Details.query.get(id)
    if feedback:
        db.session.delete(feedback)
        db.session.commit()
    return redirect(url_for('admin_dashboard'))



@app.route('/add_user', methods=['POST'])
def add_user():
    username = request.form['username']
    password = request.form['password']
    role = request.form['role']

    if role == "admin":
        user_role = "admin"
    elif role == "student":
        user_role = "student"
    else:
        return "Invalid role"




    new_user = Users(
        username=username,
        password=password,
        role=user_role
 
    )
    db.session.add(new_user)
    db.session.commit()

    return redirect(url_for('admin_dashboard'))




@app.route('/student', methods=['GET', 'POST'])
def student_page():
    if request.method == 'POST':
        new_feedback = Details(
            reg_no=request.form['reg_no'],
            name=request.form['name'],
            year=request.form['year'],
            dept=request.form['dept'],
            staff=request.form['staff'],
            course=request.form['course'],
            feedback=request.form['feedback']
        )
        db.session.add(new_feedback)
        db.session.commit()

        return jsonify({"success": True})

    return render_template('student.html')

@app.route('/thankyou')
def thank_you():
    return render_template('thankyou.html')




if __name__ == '__main__':
    app.run(debug=True)
