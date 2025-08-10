import imageio.v3 as iio
from PIL import Image

filenames = [
    r"C:\Users\HP\Downloads\cat1.jpeg",
    r"C:\Users\HP\Downloads\cat2.jpeg"
]
images = []

#standard size for all frames
target_size = (500, 500)  # width, height

for filename in filenames:
    img = Image.open(filename).resize(target_size)
    images.append(img)

#saving GIF
images[0].save(
    "cat.gif",
    save_all=True,
    append_images=images[1:],
    duration=500,
    loop=0
)
