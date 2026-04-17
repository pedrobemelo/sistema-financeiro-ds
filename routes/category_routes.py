from flask import Blueprint, request, redirect, render_template, flash
from models import db, Category

category_bp = Blueprint('categories', __name__)

@category_bp.route('/categories', methods=['POST'])
def create_category():
    data = request.form

    category = Category(
        name=data['name'],
        type=data['type'],
        user_id=data['user_id']
    )

    db.session.add(category)
    db.session.commit()

    flash("✅ Categoria criada!", "success")
    return redirect('/')


@category_bp.route('/categories/list')
def list_categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories)


@category_bp.route('/categories/delete/<int:id>', methods=['POST'])
def delete_category(id):
    category = Category.query.get(id)

    if not category:
        flash("❌ Categoria não encontrada!", "danger")
        return redirect('/')

    db.session.delete(category)
    db.session.commit()

    flash("🗑️ Categoria deletada!", "success")
    return redirect('/categories/list')