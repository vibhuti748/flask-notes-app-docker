from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path, makedirs
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dbdmhubdsfbsdfb sdfbdsf'
    website_dir = path.dirname(path.abspath(__file__))
    if not path.exists(website_dir):
        makedirs(website_dir)
    db_path = path.join(website_dir, DB_NAME)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    db.init_app(app)

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User, Note

    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login' # it tells us where do we go if we are not logged in and trying to access a page that requires login
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))  # get looks only for primary key unlike filter_by which can look for any attribute like id=id

    return app

def create_database(app):
    website_dir = path.dirname(path.abspath(__file__))
    db_file = path.join(website_dir, DB_NAME)
    if not path.exists(db_file):
        with app.app_context():
            db.create_all()
        print('Database created!')