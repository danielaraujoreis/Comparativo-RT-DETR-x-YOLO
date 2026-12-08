from ultralytics import YOLO
import pandas as pd

def inferencia(_modelo, imagem):
    modelo = YOLO(_modelo)
    resultado = modelo(imagem)
    contador = 0
    for r in resultado:
        if _modelo == "modelos/yolo26l.pt":
            r.save("saidaYOLO/saida" + str(contador) + ".jpg")
        else:
            r.save("saidaRTDETR/saida" + str(contador) + ".jpg")
        contador += 1

def validacao(_modelo, dataset):
    modelo = YOLO(_modelo)
    modeloNome = _modelo.split("/")[-1].split(".")[0]
    metricas = modelo.val(
        data=dataset,
        imgsz=640,
        batch=1,
        iou=0.5,
        rect=False,
        plots=False,
        exist_ok=True,
        conf=0.25)
    return metricas

def metricasCsv(_modelo, dataset):
    modeloNome = _modelo.split("/")[-1].split(".")[0]
    val = validacao(_modelo, dataset)
    df = pd.DataFrame.from_dict(val.box.image_metrics, orient="index")
    df.index.name = "imagem"
    df.to_csv("metricas/" + modeloNome + "-por-imagem.csv")
    resumo = {}
    resumo.update(val.results_dict)
    resumo.update(val.speed)
    df = pd.DataFrame.from_dict(resumo, orient="index")
    df.to_csv("metricas/" + modeloNome + "-resumo.csv")