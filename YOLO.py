from ultralytics import YOLO

modelo = YOLO("modelos/yolo26l.pt")

def inferencia(imagem):
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        r.save("saidaYOLO/saida" + str(contador) + ".jpg")
        contador += 1

