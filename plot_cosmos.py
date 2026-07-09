#!/usr/bin/env python

"""
Plot COSMOS soil moisture data, here for Alice Holt

Data from: https://cosmos.ceh.ac.uk/sites/ALIC1
"""
__author__ = "Martin De Kauwe"
__version__ = "1.0 (09.07.2026)"
__email__ = "mdekauwe@gmail.com"

import pandas as pd
import matplotlib.pyplot as plt

filename = COSMOS_UK_ALIC1_1D_202201010000_202312310000.csv"
df = pd.read_csv(filename, header=5, skiprows=[6, 7])
df.rename(columns={df.columns[0]: "timestamp"}, inplace=True)
df["timestamp"] = pd.to_datetime(df["timestamp"])
for col in df.columns[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# calculate 10 cm mean
df["tdt10_mean"] = df[["tdt1_vwc", "tdt2_vwc"]].mean(axis=1)

plt.figure(figsize=(9, 6))
plt.plot(df["timestamp"], df["cosmos_vwc"], label="COSMOS", lw=2)
plt.plot(df["timestamp"], df["tdt10_mean"], label="Mean TDT (10 cm)", lw=2)
plt.xlabel("Date")
plt.ylabel("Volumetric Water Content (%)")
plt.legend()
plt.tight_layout()
plt.show()
