from flask import g, redirect, url_for, request, render_template
from functools import wraps
from flask_oauthlib.provider import OAuth2Provider
from flask_sqlalchemy import SQLAlchemy

oauth = OAuth2Provider()

db = SQLAlchemy()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if g.user is None:
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function