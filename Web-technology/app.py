from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = "секретныйключ"

login_manager = LoginManager(app)
login_manager.login_view = "login"

USERS = {
    "adm": {"id": "1", 
    "username": "Пользователь", 
    "password_hash": generate_password_hash("12345"),
    }
}

class User(UserMixin):
    def __init__(self, user_id, username):
        self.id = user_id
        self.username = username

@login_manager.user_loader
def load_user(user_id):
    for data in USERS.values():
        if data["id"] == user_id:
            return User(data["id"], data["username"])
    return None

@app.route("/")
@login_required
def privetstvie():
    return render_template("privetstvie.html")

@app.route("/students")
@login_required
def students_list():
    students = ['Екатерина Иванова - группа 10А', 'Антонина Сергеева - группа 10А', 'Владмир Белых - группа 10А', 'Олег Петров - группа 11В', 'Елизавета Константинова - группа 11В', 'Наталья Ефимова - группа 11В', 'Николай Антонов - группа 14С', 'Иван Ламов - группа 14С', 'Сергей Васильев - группа 14С', 'Серафима Конская - группа 17У', 'Кирилл Картошкин - группа 17У', 'Мария Кошкина - группа 17У', 'Сергей Безруков - группа 25Ы', 'Лариса Коновалова - группа 25Ы', 'Роман Собаков - группа 25Ы']
    return render_template('students.html', students=students)

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("privetstvie"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        remember_me = "remember_me" in request.form

        user_data = USERS.get(username)

        if user_data and check_password_hash(user_data["password_hash"], password):
            user = User(user_data["id"], user_data["username"])
            login_user(user, remember=remember_me)
            return redirect(url_for("privetstvie"))

        flash("Неверный логин или пароль")

    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)