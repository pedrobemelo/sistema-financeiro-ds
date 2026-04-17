from flask import Blueprint, request, redirect, render_template, flash
from models import db, Transaction

transaction_bp = Blueprint('transactions', __name__)

@transaction_bp.route('/transactions', methods=['POST'])
def create_transaction():
    data = request.form

    value = float(data['value'])

    if value <= 0:
        flash("❌ O valor deve ser positivo!", "danger")
        return redirect('/')

    if data['type'] not in ['entrada', 'saida']:
        flash("❌ Tipo inválido!", "danger")
        return redirect('/')

    transaction = Transaction(
        description=data['description'],
        value=value,
        type=data['type'],
        date=data['date'],
        category_id=data['category_id'],
        user_id=data['user_id']
    )

    db.session.add(transaction)
    db.session.commit()

    flash("✅ Transação criada!", "success")
    return redirect('/')


@transaction_bp.route('/transactions/update/<int:id>', methods=['POST'])
def update_transaction(id):
    data = request.form
    transaction = Transaction.query.get(id)

    if not transaction:
        flash("❌ Transação não encontrada!", "danger")
        return redirect('/')

    value = float(data['value'])

    if value <= 0:
        flash("❌ O valor deve ser positivo!", "danger")
        return redirect('/')

    transaction.description = data['description']
    transaction.value = value
    transaction.type = data['type']

    db.session.commit()

    flash("✅ Transação atualizada!", "success")
    return redirect('/')


@transaction_bp.route('/transactions/delete/<int:id>', methods=['POST'])
def delete_transaction(id):
    transaction = Transaction.query.get(id)

    if not transaction:
        flash("❌ Transação não encontrada!", "danger")
        return redirect('/')

    db.session.delete(transaction)
    db.session.commit()

    flash("🗑️ Transação deletada!", "success")
    return redirect('/')


@transaction_bp.route('/transactions/list')
def list_transactions():
    transactions = Transaction.query.all()
    return render_template('transactions.html', transactions=transactions)