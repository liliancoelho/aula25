import polars as pl

df = pl.scan_csv("202602_NovoBolsaFamilia_utf8.csv")

df.collect().write_parquet("202602_NovoBolsaFamilia_utf8_limpo.parquet")