def make_qr(text):
    import qrcode
    img = qrcode.make(text)
    img.save("qr.png")
    return "QR-код збережено у файл qr.png"