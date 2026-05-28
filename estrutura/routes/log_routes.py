from flask import Blueprint, render_template

log_bp = Blueprint('logs', __name__)

@log_bp.route('/')
def home():
    return render_template('index.html')
    