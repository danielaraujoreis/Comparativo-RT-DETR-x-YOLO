# Comparativo-RT-DETR-x-YOLO
Repositório para o trabalho avaliativo do 8° período do curso de Engenharia da Computação.

Autor: Daniel Araujo dos Reis Silva.

Instituição: Centro Universitário de Volta Redonda - UNIFOA.

Esse repositório tem como objetivo realizar uma comparação entre os modelos de visão computacional da família YOLO e o RT-DETR, da Baidu, expondo os resultados em um artigo científico elaborado pelo autor.

## Especificações e ambiente computacional utilizado
- Modelo 1: YOLO26l (large).
- Modelo 2: RT-DETR-l (large).
- OS: Arch Linux - kernel v7.3.6-arch1-2 (64-bit).
- Processador: 16×AMD Ryzen 7 5700X 8-Core Processor.
- Memória: 16GB RAM DDR4 2666MHz.
- Python: v3.14.10.
- Ultralytics: v8.4.226.
- Pandas: v3.1.2.
- Dataset: coco128, disponível em: `https://github.com/ultralytics/assets/releases/download/v0.0.0/coco128.zip`.


## Parâmetros utilizados nas inferências
- imgsz=640.
- batch=1.
- iou=0.5.
- rect=False.
- plots=False.
- conf=0.25.

## Como reproduzir o experimento:
Clone o repositório.

Linux:
```bash
git clone https://github.com/danielaraujoreis/Comparativo-RT-DETR-x-YOLO.git
cd Comparativo-RT-DETR-x-YOLO/
```
Obs: Clone o repositório em um diretório interno do sistema operacional. A utilização do programa em um disco externo ou montado pode diminuir a velocidade das inferências, alterando os resultados significativamente.

Execute o setup.py, para a instalação do ambiente .venv e as bibliotecas listadas em `requirements.txt`.

Linux:
```bash
./setup.sh
```
Execute o programa.

Linux:
```bash
./start.sh
```
Os resultados das inferências serão criados nas pastas `saidaYOLO/` e `saidaRTDETR/`, e as métricas geradas serão criadas em .csv nas pastas `metricas/`.
