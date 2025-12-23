from interface import fenetre_start



if __name__ == "__main__":
    fenetre_start()
    
























#import tensorflow as tf
#import matplotlib.pyplot as plt
#import numpy as np
#import random

#from PIL import Image
#import test

#mnist = tf.keras.datasets.mnist
#model = tf.keras.models.Sequential([
    #tf.keras.layers.Flatten(input_shape = (28,28)),
    #tf.keras.layers.Dense(128, activation= "relu"),
    #tf.keras.layers.Dropout(0.2),
    #tf.keras.layers.Dense(10, activation = "softmax")
    #])

#model.compile(
    #optimizer = "adam",
    #loss = "sparse_categorical_crossentropy",
    #metrics = ["accuracy"]

#)


#(x_train, y_train), (x_test, y_test) = mnist.load_data()


#def image_chargement():
    #image = Image.open("C:/Users/Gamer/Documents/ai_project/ai_number.png")
    #image = image.resize((28,28))
    #image = image.convert("L")
    #print(image.getbbox())
    #image.show()

#     image_array = np.array(image)
#     image_array = 1 - image_array/ 255.0
#     image_array = image_array.reshape(1, 28, 28)

#     return image_array

# image_perso = image_chargement()



# x_train = x_train/255

# model.fit(x_train, y_train, epochs = 6)


# model.evaluate(x_test/255, y_test)

# pred = model.predict(image_perso)
# chiffre_pred = np.argmax(pred)
# print("Chiffre prédit :", chiffre_pred)

# plt.title(f"le chiffre predit est {chiffre_pred}")
# plt.imshow(image_perso[0], cmap= 'gray')
# plt.show()
