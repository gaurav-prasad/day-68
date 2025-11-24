import werkzeug.security
from flask import Flask, render_template, request, url_for, redirect, flash, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String
from flask_login import UserMixin, login_user, LoginManager, login_required, current_user, logout_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key-goes-here'

login_manager = LoginManager()
login_manager.init_app(app)

# CREATE DATABASE


class Base(DeclarativeBase):
    pass


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# CREATE TABLE IN DB


class User(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(100))
    name: Mapped[str] = mapped_column(String(1000))


with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        reg_name= request.form.get("name")
        reg_email = request.form.get("email")
        reg_pwd = request.form.get("password")
        reg_pwd=werkzeug.security.generate_password_hash(reg_pwd,method="pbkdf2:sha256", salt_length=8)
        user_obj=User(email=reg_email, password=reg_pwd, name=reg_name)
        db.session.add(user_obj)
        db.session.commit()
        return render_template("secrets.html", name= reg_name)

    return render_template("register.html")


class LoginForm:
    is_authenticated=""
    is_active=""
    is_anonymous=""

    def get_id(self):
        pass


@app.route('/login')
def login():
    form = LoginForm()
    if form.validate_on_submit():
    return render_template("login.html")


@app.route('/secrets')
def secrets():
    return render_template("secrets.html")


@app.route('/logout')
def logout():
    pass


@app.route('/download')
def download():
    pass


if __name__ == "__main__":
    app.run(port=4023,debug=True)
