from ultralytics import YOLO

modelo = YOLO("modelos/yolo26l.pt")

def inferenciaYOLO(imagem):
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        r.save("saidaYOLO/saida" + str(contador) + ".jpg")
        contador += 1

def inferenciaRTDETR(imagem):
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        r.save("saidaRT-DETR/saida" + str(contador) + ".jpg")
        contador += 1