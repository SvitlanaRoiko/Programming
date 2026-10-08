def create_image():
    from PIL import Image
    img = Image.new("RGB", (200, 100), color="blue")
    img.save("image.png")
    return "Картинку image.png створено в папці lab4"