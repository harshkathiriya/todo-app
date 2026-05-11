from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask import jsonify

app = Flask(__name__)

# PostgreSQL Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:admin@localhost:5432/todo_app'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Todo(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    content = db.Column(db.String(200), nullable=False)

    email = db.Column(db.String(100), nullable=False)

    completed = db.Column(db.Integer, default=0)

    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Task {self.id}>'

# Home Page
@app.route('/', methods=['POST', 'GET'])
def index():

    if request.method == 'POST':

        task_content = request.form['content']

        new_task = Todo(content=task_content)

        try:
            db.session.add(new_task)

            db.session.commit()

            return redirect('/')

        except Exception as e:
            return str(e)

    else:

        tasks = Todo.query.order_by(Todo.date_created).all()

        task_list = []

        for task in tasks:

            task_list.append({
                "id": task.id,
                "content": task.content,
                "completed": task.completed,
                "date_created": task.date_created
            })

        return jsonify(task_list)

# Delete Task
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):

    task_to_delete = Todo.query.get_or_404(id)

    try:

        db.session.delete(task_to_delete)

        db.session.commit()

        return redirect('/')

    except Exception as e:

        return str(e)

# Update Task
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    task = Todo.query.get_or_404(id)

    if request.method == 'POST':

        task.content = request.form['content']

        try:

            db.session.commit()

            return redirect('/')

        except Exception as e:

            return str(e)

    else:

        return render_template('update.html', task=task)

@app.route('/contact', methods=['GET', 'POST'])
def contact():

    if request.method == 'POST':

        name = request.form['name']

        email = request.form['email']

        message = request.form['message']

        contact_task = Todo(content=task_content)

        print(name)
        print(email)
        print(message)

        return "Message Sent Successfully"

    return render_template('contact.html')

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(debug=True)