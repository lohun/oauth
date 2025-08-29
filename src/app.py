from flask import Flask
from .utility import oauth, db
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///oauth.db'
db.init_app(app)
migrate = Migrate(app, db)



def create_app():
    oauth.init_app(app)
    app.config['DEBUG'] = True
    app.config['SECRET_KEY'] = "OJNFOJQN enfoenf  OO1132\][@]"

    return app