import numpy as np
import pandas as pd

def func_calc_percentual_valores_ausentes(df):
    totalCells = np.prod(df.shape)
    totalMissing = df.isnull().sum().sum()
    print("O dataset tem", round((totalMissing / totalCells) * 100, 2), "% de valores ausentes.")

def func_calc_percentual_valores_ausentes_linha(df):
    missing_rows = df.isnull().any(axis=1).sum()
    total_rows = df.shape[0]
    print(round((missing_rows / total_rows) * 100, 2), "% das linhas contêm pelo menos um valor ausente.")

def func_calc_percentual_valores_ausentes_coluna(df):
    mis_val = df.isnull().sum()
    mis_val_percent = 100 * mis_val / len(df)
    mis_val_dtype = df.dtypes
    mis_val_table = pd.concat([mis_val, mis_val_percent, mis_val_dtype], axis=1)
    mis_val_table = mis_val_table.rename(columns={0: 'Valores Ausentes', 1: '% de Valores Ausentes', 2: 'Dtype'})
    mis_val_table = mis_val_table[mis_val_table['Valores Ausentes'] != 0].sort_values('% de Valores Ausentes', ascending=False).round(2)
    print(f"O dataset tem {df.shape[1]} colunas.\nEncontrado: {mis_val_table.shape[0]} colunas com valores ausentes.")
    if mis_val_table.shape[0] == 0:
        return None
    return mis_val_table

def fix_missing_ffill(df, col):
    count = df[col].isna().sum()
    df[col] = df[col].fillna(method='ffill')
    print(f"{count} valores ausentes na coluna {col} foram substituídos usando forward-fill.")
    return df[col]

def fix_missing_bfill(df, col):
    count = df[col].isna().sum()
    df[col] = df[col].fillna(method='bfill')
    print(f"{count} valores ausentes na coluna {col} foram substituídos usando backward-fill.")
    return df[col]

def fix_missing_median(df, col):
    median = df[col].median()
    count = df[col].isna().sum()
    df[col] = df[col].fillna(median)
    print(f"{count} valores ausentes na coluna {col} foram substituídos pela mediana {median}.")
    return df[col]

def fix_missing_value(df, col, value):
    count = df[col].isna().sum()
    df[col] = df[col].fillna(value)
    if isinstance(value, str):
        print(f"{count} valores ausentes na coluna {col} foram substituídos por '{value}'.")
    else:
        print(f"{count} valores ausentes na coluna {col} foram substituídos por {value}.")
    return df[col]

def drop_duplicates(df):
    old = df.shape[0]
    df.drop_duplicates(inplace=True)
    count = old - df.shape[0]
    if count == 0:
        print("Nenhuma linha duplicada foi encontrada.")
    else:
        print(f"{count} linhas duplicadas foram removidas.")

def drop_rows_with_missing_values(df):
    old = df.shape[0]
    df.dropna(inplace=True)
    count = old - df.shape[0]
    print(f"{count} linhas contendo valores ausentes foram descartadas.")

def drop_columns(df, columns):
    if isinstance(columns, str):
        columns = [columns]
    df.drop(columns=columns, axis=1, inplace=True)
    count = len(columns)
    if count == 1:
        print(f"{count} coluna foi descartada.")
    else:
        print(f"{count} colunas foram descartadas.")