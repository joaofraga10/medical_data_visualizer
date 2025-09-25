# Medical Data Visualizer

Implementação do projeto **Medical Data Visualizer** (freeCodeCamp).

## Ficheiros
- `medical_data_visualizer.py` – preparação dos dados, `draw_cat_plot()` e `draw_heat_map()`.
- `main.py` – gera `catplot.png` e `heatmap.png` e corre testes.
- `test_module.py` – testes básicos.
- `requirements.txt` – dependências.

## Como correr
```bash
pip install -r requirements.txt
python3 main.py
```

Se o ficheiro `medical_examination.csv` não existir, o código tenta descarregar automaticamente de fontes públicas. Sem internet, coloca o dataset na raiz do projeto com esse nome.
