from PIL import Image

image = Image.open('input.jpg')
# Convert RGB mode to ensure PDF compatibility
if image.mode in ("RGBA", "P"):
    image = image.convert("RGB")

image.save('output.pdf', resolution=100.0)