import pandas as pd
import os

def carregar_dados():
    caminho = os.path.join(os.path.dirname(__file__), "..", "data", "producao.csv")
    df = pd.read_csv(caminho)
    print(f"Dados carregados: {len(df)} registros")
    return df

if __name__ == "__main__":
    carregar_dados()
