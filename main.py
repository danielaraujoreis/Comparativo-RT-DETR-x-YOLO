import modelos

def main():
    modelos.inferencia("modelos/rtdetr-l.pt","coco128/images/train2017/")
    modelos.inferencia("modelos/yolo26l.pt","coco128/images/train2017/")
    modelos.metricasCsv("modelos/rtdetr-l.pt","coco128.yaml")
    modelos.metricasCsv("modelos/yolo26l.pt","coco128.yaml")

if (__name__ == "__main__"):
    main()