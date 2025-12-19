import qrcode
from pathlib import Path
from flask import current_app

def generate_qr_code(product_sku, product_name):
    """Generate QR code for product"""
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # QR code data
        data = f"SKU: {product_sku}\nName: {product_name}"
        qr.add_data(data)
        qr.make(fit=True)
        
        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save QR code
        qr_folder = Path(current_app.config['QRCODE_FOLDER'])
        qr_folder.mkdir(parents=True, exist_ok=True)
        
        filename = f"{product_sku}_qr.png"
        filepath = qr_folder / filename
        img.save(filepath)
        
        return filename
    except Exception as e:
        print(f"Error generating QR code: {e}")
        return None