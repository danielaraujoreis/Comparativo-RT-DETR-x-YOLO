from ultralytics import YOLO

modelo = YOLO("yolo26l.pt")

def inferenciaYOLO(imagem):
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        r.save("saidaYOLO/saida" + str(contador) + ".jpg")
        contador += 1