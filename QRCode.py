import qrcode
# pip install qrcode[pil] # Ensure you have the Pillow library installed for image handling

    # qr = qrcode.make("Hej gruppe, hilsen Marc!")
    # qr.save("mc_qr_code.png")

qr = qrcode.QRCode(
    version=1,
    box_size=15,
    border=15
)

data = "https://web-production-75340.up.railway.app/"
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save("Bodil_Energi_Flyer_Web.png")