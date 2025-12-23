import qrcode

url = input("Enter the URL: ").strip()
file_path = r"C:\Users\Shana\OneDrive\Desktop\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save(file_path)

print("QR Code generated successfully!")
