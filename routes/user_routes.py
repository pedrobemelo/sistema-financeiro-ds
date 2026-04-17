from flask import Blueprint, request, redirect, render_template, flash
from models import db, User

user_bp = Blueprint('users', __name__)

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.form

    user = User(
        name=data['name'],
        email=data['email']
    )

    db.session.add(user)
    db.session.commit()

    flash("✅ Usuário criado com sucesso!", "success")
    return redirect('/')


@user_bp.route('/users/list')
def list_users():
    users = User.query.all()
    return render_template('users.html', users=users)


@user_bp.route('/users/delete/<int:id>', methods=['POST'])
def delete_user(id):
    user = User.query.get(id)

    if not user:
        flash("❌ Usuário não encontrado!", "danger")
        return redirect('/')

    db.session.delete(user)
    db.session.commit()

    flash("🗑️ Usuário deletado!", "success")
    return redirect('/users/list')