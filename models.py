from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    products = db.relationship(
        'Product',
        backref='category',
        lazy=True
    )

    def __repr__(self):
        return f"<Category {self.name}>"


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(80), unique=True, nullable=False)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)

    category_id = db.Column(
        db.Integer,
        db.ForeignKey('category.id'),
        nullable=True
    )

    cost_price = db.Column(db.Numeric(12, 2), default=0)
    selling_price = db.Column(db.Numeric(12, 2), default=0)
    quantity = db.Column(db.Integer, default=0)
    reorder_level = db.Column(db.Integer, default=5)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    transactions = db.relationship(
        'InventoryTransaction',
        backref='product',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def adjust_stock(self, delta, reference=None, remarks=None):
        # delta positive = stock in, negative = stock out
        self.quantity = (self.quantity or 0) + int(delta)

        txn = InventoryTransaction(
            product_id=self.id,
            transaction_type='in' if int(delta) >= 0 else 'out',
            quantity=abs(int(delta)),
            reference=reference,
            remarks=remarks
        )

        db.session.add(self)
        db.session.add(txn)
        db.session.commit()

        return txn

    def __repr__(self):
        return f"<Product {self.name}>"


class InventoryTransaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(
        db.Integer,
        db.ForeignKey('product.id'),
        nullable=False
    )
    transaction_type = db.Column(db.String(10), nullable=False)  # in / out / adjust
    quantity = db.Column(db.Integer, nullable=False)
    reference = db.Column(db.String(120))
    remarks = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
