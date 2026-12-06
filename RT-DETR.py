from ultralytics import YOLO

modelo = YOLO("modelos/rtdetr-l.pt")

def inferencia(imagem):
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        r.save("saidaRT-DETR/saida" + str(contador) + ".jpg")
        contador += 1