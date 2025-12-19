# seed_db.py
from app import create_app
from models import db, User, Category, Product, InventoryTransaction
from datetime import datetime
from random import randint

app = create_app()

with app.app_context():
    # Create tables
    db.create_all()

    # --- Admin user ---
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()

    # --- Categories ---
    c1 = Category.query.filter_by(name='Stationery').first()
    if not c1:
        c1 = Category(name='Stationery', description='Paper, pens, markers')
        db.session.add(c1)

    c2 = Category.query.filter_by(name='Electronics').first()
    if not c2:
        c2 = Category(name='Electronics', description='Cables, drives, batteries')
        db.session.add(c2)
    db.session.commit()

    # --- Products ---
    p1 = Product.query.filter_by(sku='PEN-001').first()
    if not p1:
        p1 = Product(sku='PEN-001', name='Ballpoint Pen', description='Blue ink pen',
                     category_id=c1.id, quantity=100, cost_price=2.0, selling_price=5.0)
        db.session.add(p1)

    p2 = Product.query.filter_by(sku='NTB-01').first()
    if not p2:
        p2 = Product(sku='NTB-01', name='Notebook A5', description='100-page notebook',
                     category_id=c1.id, quantity=50, cost_price=10.0, selling_price=25.0)
        db.session.add(p2)

    p3 = Product.query.filter_by(sku='USB-16').first()
    if not p3:
        p3 = Product(sku='USB-16', name='USB Drive 16GB', description='USB 3.0',
                     category_id=c2.id, quantity=30, cost_price=150.0, selling_price=300.0)
        db.session.add(p3)

    db.session.commit()  # important!

    # --- Inventory Transactions ---
    if not InventoryTransaction.query.first():
        products = [p1, p2, p3]
        months = [
            datetime(2024, 6, 10),
            datetime(2024, 7, 15),
            datetime(2024, 8, 5),
            datetime(2024, 9, 20),
            datetime(2024, 10, 1)
        ]

        for product in products:
            for month in months:
                t = InventoryTransaction(
                    product_id=product.id,
                    quantity=-randint(1, 10),  # negative for "out"
                    transaction_type='out',
                    created_at=month
                )
                db.session.add(t)
        db.session.commit()  # important final commit

print("Seeded database with transactions for chart!")
