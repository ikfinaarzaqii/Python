import pickle
from skimage.io import imread
from skimage.transform import resize

categories = ['empty', 'not_empty']  # urutannya harus sama dengan training

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# ganti dengan nama file gambar yang mau dites
image_path = 'data/clf-data/clf-data/empty/00000000_00000164.jpg'

img = imread(image_path)
img = resize(img, (15, 15))
features = img.flatten()

prediction = model.predict([features])
print('Hasil prediksi:', categories[prediction[0]])