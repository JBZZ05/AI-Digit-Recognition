from tkinter import *
from PIL import Image, ImageDraw
import numpy as np
import tensorflow as tf

# Préparation du modèle 
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Normalisation des données d'entraînement
x_train, x_test = x_train / 255.0, x_test / 255.0

model = tf.keras.models.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation="softmax")
])

model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])

# On entraîne rapidement
print("Entraînement de l'IA en cours...")
model.fit(x_train, y_train, epochs=10) 

def fenetre_start():
    window = Tk()
    window.geometry("800x650")
    window.configure(bg="#1e272e")
    window.title("AI NUMBER RECOGNITION")

    canvas_w, canvas_h = 500, 500

    # INITIALISATION PIL (La mémoire invisible)
    # Fond noir (0), mode "L" (niveaux de gris)
    ma_feuille_pil = Image.new("L", (canvas_w, canvas_h), 0)
    mon_stylo_pil = ImageDraw.Draw(ma_feuille_pil)

    #INTERFACE TKINTER
    my_canva = Canvas(
        window,
        width=canvas_w,
        height=canvas_h,
        bg="white", # L'utilisateur voit du blanc
        highlightthickness=2,
        highlightbackground="#34e7e4"
    )
    my_canva.place(x=150, y=50)

    def draw(event):
        r = 12 # Rayon du trait
        x1, y1 = (event.x - r), (event.y - r)
        x2, y2 = (event.x + r), (event.y + r)
        
        # Dessin sur Tkinter (Noir sur Blanc pour l'humain)
        my_canva.create_oval(x1, y1, x2, y2, fill="black", outline="black")
        
        # Dessin sur PIL (Blanc sur Noir pour l'IA)
        mon_stylo_pil.ellipse([x1, y1, x2, y2], fill=255, outline=255)

    def effacer():
        # On vide le canvas Tkinter
        my_canva.delete("all")
        # On réinitialise l'image PIL en noir
        nonlocal ma_feuille_pil, mon_stylo_pil
        ma_feuille_pil = Image.new("L", (canvas_w, canvas_h), 0)
        mon_stylo_pil = ImageDraw.Draw(ma_feuille_pil)
        print("Canevas réinitialisé.")

    def prepa_image():
        # Redimensionnement vers le format MNIST (28x28)
        img_resized = ma_feuille_pil.resize((28, 28))
        
        # Conversion en tableau Numpy et normalisation (0 à 1)
        img_array = np.array(img_resized) / 255.0
        
        # Ajout de la dimension "batch" (1, 28, 28)
        img_array = img_array.reshape(1, 28, 28)
        return img_array

    def predire():
        img_input = prepa_image()
        prediction = model.predict(img_input)
        chiffre_pred = np.argmax(prediction)
        certitude = np.max(prediction) * 100
        print(f"Résultat : {chiffre_pred} ({certitude:.2f}%)")

    #BOUTONS
    my_canva.bind("<B1-Motion>", draw)
    
    btn_predict = Button(window, text="Prédire", command=predire, bg="#05c46b", fg="white", font=("Arial", 12, "bold"))
    btn_predict.place(x=300, y=570, width=100)

    btn_clear = Button(window, text="Effacer", command=effacer, bg="#ff3f34", fg="white", font=("Arial", 12, "bold"))
    btn_clear.place(x=420, y=570, width=100)

    window.mainloop()



