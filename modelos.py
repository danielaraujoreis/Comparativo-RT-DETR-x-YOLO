from ultralytics import YOLO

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
        save_dir="metricas/" + modeloNome,
        name="val-" + modeloNome, exist_ok=True)
    csv = metricas.to_csv()
    with open("metricas/" + modeloNome + "/" + modeloNome + ".csv", "w") as f:
        f.write(csv)