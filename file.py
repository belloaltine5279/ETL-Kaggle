# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: hydrogen
#       format_version: '1.3'
#       jupytext_version: 1.19.3
#   kernelspec:
#     display_name: base
#     language: python
#     name: python3
# ---

# %%
import os
import pandas as pd

directory = os.path.join(os.getcwd(), "input_file")
files = ["AGE_GROW_TABLE.csv", "FISH_TABLE.csv", "LAB_COUNTS.csv", "STOMACH_TABLE.csv"]

dfs = {}
for file in files:
    name = file.replace(".csv", "")
    dfs[name] = pd.read_csv(os.path.join(directory, file))

# Puis : dfs["FISH_TABLE"].head()

# %%
!python -m pip install -r newone.txt

# %%
dfs["FISH_TABLE"].head()
