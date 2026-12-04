from ultralytics import YOLO

modelo = YOLO("yolo26s.pt")

def inferenciaYOLO(imagem):
    resultado = modelo(imagem)
    for r in resultado:
        r.save("saida.jpg")