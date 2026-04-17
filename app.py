from flask import Flask, render_template
from models import db, User, Transaction
from flask_migrate import Migrate
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "chave_secreta"

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

from routes.user_routes import user_bp
from routes.category_routes import category_bp
from routes.transaction_routes import transaction_bp

app.register_blueprint(user_bp)
app.register_blueprint(category_bp)
app.register_blueprint(transaction_bp)


@app.route('/')
def home():
    users = User.query.all()
    transactions = Transaction.query.all()

    user_saldos = {}

    for user in users:
        saldo = 0
        for t in transactions:
            if t.user_id == user.id:
                if t.type == 'entrada':
                    saldo += t.value
                else:
                    saldo -= t.value

        user_saldos[user.id] = saldo

    return render_template(
        'index.html',
        users=users,
        transactions=transactions,
        user_saldos=user_saldos
    )


if __name__ == "__main__":
    app.run(debug=True)