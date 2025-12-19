from flask_mail import Mail, Message
from flask import current_app
from models import Product

mail = Mail()

def check_and_send_low_stock_alerts():
    """Check for low stock products and send email alerts"""
    try:
        low_stock_products = Product.query.filter(
            Product.quantity <= Product.reorder_level
        ).all()
        
        if low_stock_products:
            send_low_stock_email(low_stock_products)
            return len(low_stock_products)
        return 0
    except Exception as e:
        print(f"Error checking low stock: {e}")
        return 0

def send_low_stock_email(products):
    """Send email alert for low stock products"""
    try:
        if not current_app.config.get('MAIL_USERNAME'):
            print("Email not configured. Skipping alert.")
            return
        
        msg = Message(
            subject="⚠️ Low Stock Alert - Inventory System",
            recipients=[current_app.config['LOW_STOCK_ALERT_EMAIL']]
        )
        
        body = "The following products are running low on stock:\n\n"
        for p in products:
            body += f"• {p.name} (SKU: {p.sku})\n"
            body += f"  Current: {p.quantity} units | Reorder Level: {p.reorder_level}\n\n"
        
        body += "\nPlease reorder these items soon.\n"
        msg.body = body
        
        mail.send(msg)
        print(f"✓ Low stock alert sent for {len(products)} products")
    except Exception as e:
        print(f"✗ Error sending email: {e}")