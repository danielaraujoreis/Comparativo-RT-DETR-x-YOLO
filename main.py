import YOLO
import RTDETR

def main():
    YOLO.inferencia("entrada/")
    RTDETR.inferencia("entrada/")

if (__name__ == "__main__"):
    main()