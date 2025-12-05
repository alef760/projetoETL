
import numpy as np
import pandas as pd

# ==========================
# Módulo: estrategia3.py (atualizado)
# Tratamento de outliers
# ==========================

class TrataOutlier:
    def __init__(self, df: pd.DataFrame) -> None:
        self.df = df.copy()

    def _get_fences(self, col):
        Q1, Q3 = self.df[col].quantile(0.25), self.df[col].quantile(0.75)
        IQR = Q3 - Q1
        cut_off = IQR * 1.5
        return Q1, Q3, IQR, Q1 - cut_off, Q3 + cut_off

    def count_outliers(self, columns):
        """Conta o número de outliers por coluna."""
        outlier_counts = {}
        for col in columns:
            Q1, Q3, IQR, lower, upper = self._get_fences(col)
            mask = (self.df[col] < lower) | (self.df[col] > upper)
            outlier_counts[col] = mask.sum()
        return outlier_counts

    def calc_skew(self, columns=None):
        """Calcula o skewness das colunas numéricas."""
        if columns is None:
            columns = self.df.select_dtypes(include=[np.number]).columns
        return {col: self.df[col].skew() for col in columns}

    def remove_outliers(self, columns):
        """Remove linhas contendo outliers nas colunas informadas."""
        for col in columns:
            Q1, Q3, IQR, lower, upper = self._get_fences(col)
            before = self.df.shape[0]
            self.df = self.df[(self.df[col] >= lower) & (self.df[col] <= upper)]
            removed = before - self.df.shape[0]
            print(f"{removed} registros removidos da coluna {col}.")
        return self.df

    def replace_outliers_with_fences(self, columns):
        """Substitui outliers pelos limites inferior e superior."""
        for col in columns:
            Q1, Q3, IQR, lower, upper = self._get_fences(col)
            self.df[col] = np.clip(self.df[col], lower, upper)
        return self.df

    def get_overview(self, columns):
        """Gera uma visão geral das colunas com estatísticas e outliers."""
        overview_data = []
        for col in columns:
            Q1, Q3, IQR, lower, upper = self._get_fences(col)
            outliers = ((self.df[col] < lower) | (self.df[col] > upper)).sum()
            row = {
                'Min': self.df[col].min(),
                'Q1': Q1,
                'Median': self.df[col].median(),
                'Q3': Q3,
                'Max': self.df[col].max(),
                'IQR': IQR,
                'Lower fence': lower,
                'Upper fence': upper,
                'Skew': self.df[col].skew(),
                'Num_Outliers': outliers,
                '%_Outliers': round((outliers / len(self.df)) * 100, 2)
            }
            overview_data.append(row)

        overview_df = pd.DataFrame(overview_data, index=columns)
        overview_df.index.name = 'Coluna'
        return overview_df.sort_values('Num_Outliers', ascending=False)
