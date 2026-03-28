import io
from pathlib import Path

import pandas as pd
import polars as pl


csv_path = "data.csv"
_path = Path(csv_path)


# --- pandas read / slice / filter ---
df = pd.read_csv(csv_path) if _path.exists() else pd.DataFrame({"column_a": [0.6, 0.2], "column_b": ["ax", "by"]})
reduced = df[["column_a", "column_b"]]
filtered = df[df["column_a"] > 0.5]
str_filtered = df[df["column_b"].astype(str).str.startswith("a")]
unique_vals = df["column_a"].unique().tolist()


# --- groupby + concat ---
dfs: list[pd.DataFrame] = []
for _key, group_df in df.groupby(["column_a"], dropna=False):
    dfs.append(group_df)
concat_df = pd.concat(dfs, ignore_index=True) if dfs else df


# --- polars ---
lf = pl.scan_csv(csv_path) if _path.exists() else pl.LazyFrame({"column_a": [0.6, 0.2], "column_b": ["ax", "by"]})
pl_df = lf.collect()
pl_filt = pl_df.filter(pl.col("column_a") > 0.5)


# --- to_csv in memory ---
buf = io.StringIO()
df.to_csv(buf, index=False)
csv_str = buf.getvalue()
