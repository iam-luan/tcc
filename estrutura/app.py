from flask import Flask
from routes.log_routes import log_bp


app = Flask(__name__)

#conecta o blueprint 
app.register_blueprint(log_bp)

if __name__ == '__main__':
    app.run(debug=True)