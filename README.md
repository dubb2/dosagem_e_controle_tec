# Concreto: dosagem (IPT/EPUSP) e controle (NBR 12655:2022)

App Streamlit multipágina, projeto didático (MCC I, UFMT).

- `dosagem.py` + `pages/1_Dosagem.py`: leis de Abrams, Lyse e Molinari, traço e consumo por m³.
- `controle.py` + `pages/2_Controle.py`: fck,est do lote e aceitação.
- A página Dosagem repassa fck e condição de preparo ao Controle.

## Rodar
    pip install -r requirements.txt pytest
    pytest
    streamlit run app.py

## Deploy
GitHub + share.streamlit.io, arquivo principal `app.py`.

## Confira na norma (constantes no código)
- sd por condição de preparo (A 4,0 · B 5,5 · C 7,0 MPa), em `dosagem.SD`
- a/c máximo e fck mínimo por classe de agressividade, em `dosagem.CAA`
- Tabela 9 (ψ6) e interpolação para n = 9, 11, 13, 15, em `controle.py`
- Os dados de laboratório que vêm preenchidos são HIPOTÉTICOS.
