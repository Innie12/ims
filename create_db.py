# create_db.py
from app import create_app
from models import db

# Create Flask app
app = create_app()

# Create database tables within app context
with app.app_context():
    db.create_all()
    print("Database Created!")
