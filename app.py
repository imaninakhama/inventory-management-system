from flask import Flask
import routes

app = Flask(__name__)

# Initialize inventory database
app.config['INVENTORY'] = []
app.config['ID_COUNTER'] = 1

# Register routes from routes.py
app.register_blueprint(routes.inventory_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5000)