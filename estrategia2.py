import numpy as np
import pandas as pd

# ==========================
# Módulo: estrategia2.py (versão corrigida)
# Conversão e manipulação de tipos de dados com segurança
# ==========================

def convert_to_string(df, columns):
    """
    Converte colunas selecionadas para string.
    Ignora colunas inexistentes.
    """
    for col in columns:
        if col in df.columns:
            df[col] = df[col].astype("string")
        else:
            print(f"[Aviso] Coluna '{col}' não encontrada no DataFrame.")
    return df


def convert_to_int(df, columns):
    """
    Converte colunas selecionadas para inteiro com segurança.
    - Converte valores inválidos para NaN
    - Substitui NaN por 0
    - Arredonda valores decimais antes da conversão
    """
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')  # força números
            df[col] = df[col].fillna(0).round().astype(int)    # trata NaN e float
        else:
            print(f"[Aviso] Coluna '{col}' não encontrada no DataFrame.")
    return df


def convert_to_datetime(df, columns, fmt=None):
    """
    Converte colunas selecionadas para datetime.
    - Ignora colunas inexistentes
    - Formato opcional: fmt='%Y-%m-%d %H:%M:%S'
    """
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], format=fmt, errors='coerce')
        else:
            print(f"[Aviso] Coluna '{col}' não encontrada no DataFrame.")
    return df


def multiply_by_factor(df, columns, factor):
    """
    Multiplica colunas numéricas por um fator.
    Ignora colunas não numéricas.
    """
    for col in columns:
        if col in df.columns:
            if np.issubdtype(df[col].dtype, np.number):
                df[col] = df[col] * factor
            else:
                print(f"[Aviso] Coluna '{col}' não é numérica e foi ignorada.")
        else:
            print(f"[Aviso] Coluna '{col}' não encontrada no DataFrame.")
    return df
