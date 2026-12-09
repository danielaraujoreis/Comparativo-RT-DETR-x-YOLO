# Comparação entre RT-DETR e YOLO
Repositório para o trabalho avaliativo do 8° período do curso de Engenharia da Computação. UNIFOA - Centro Universitário de Volta Redonda.

Esse repositório tem como objetivo comparar modelos de detecção de objetos da família YOLO e o RT-DETR, da Baidu. Os resultados obtidos serão expostos em um artigo científico elaborado pelo autor.

## Especificações e ambiente computacional utilizado
- Modelo 1: YOLO26l (large).
- Modelo 2: RT-DETR-l (large).
- OS: Arch Linux - kernel v7.3.6-arch1-2 (64-bit).
- Processador: AMD Ryzen 7 5700X (8 núcleos/16 threads).
- Memória: 16GB RAM DDR4 2666MHz.
- Python: v3.14.10.
- Ultralytics: v8.4.226.
- Pandas: v3.1.2.
- Dataset: coco128, disponível em: `https://github.com/ultralytics/assets/releases/download/v0.0.0/coco128.zip`.

No experimento foi utilizado a CPU para as inferências e validações dos modelos.

## Parâmetros utilizados nas inferências
- imgsz=640 - Resolução utilizada nas imagens.
- batch=1 - Uma imagem processada por lote.
- iou=0.5 - Limiar para supressão de caixas sobrepostas.
- rect=False - Desabilita o redimensionamento retangular.
- plots=False - Desabilita a geração de gráficos durante a execução.
- conf=0.25 - Confiança mínima para configurar uma detecção.

Os parâmetros foram aplicados aos dois modelos.

## Como reproduzir o experimento:
Clone o repositório.

### Linux:
```bash
git clone https://github.com/danielaraujoreis/Comparativo-RT-DETR-x-YOLO.git
cd Comparativo-RT-DETR-x-YOLO/
```
----
Obs: Clone o repositório em um diretório interno do sistema operacional. A utilização do programa em um disco externo ou montado pode diminuir a velocidade das inferências, alterando os resultados significativamente.

Execute o setup.sh, para a instalação do ambiente .venv e as bibliotecas listadas em `requirements.txt`.

### Linux:
```bash
./setup.sh
```
----
Execute o programa.

### Linux:
```bash
./start.sh
```
----
Os resultados das inferências serão criados nas pastas `saidaYOLO/` e `saidaRTDETR/`, e as métricas geradas serão criadas em .csv nas pastas `metricas/`.
