import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\Lenovo\OneDrive\Desktop\Projects\Spotify\raw data\spotify_history.csv")
# df.info(memory_usage="deep")

df.drop_duplicates(inplace=True)

df["date"]=pd.to_datetime(df["date"])
df["release_date"]=pd.to_datetime(df["release_date"],format="mixed")

df["position"]=pd.to_numeric(df["position"],downcast="integer")
df["popularity"]=pd.to_numeric(df["popularity"],downcast="integer")
df["duration_ms"]=pd.to_numeric(df["duration_ms"],downcast="integer")
df["total_tracks"]=pd.to_numeric(df["total_tracks"],downcast="integer")

df["album_type"]=df["album_type"].astype(dtype="category")
df["artist"]=df["artist"].astype(dtype="category")


df.info(memory_usage="deep")
print(df.head()) 

# df.to_csv("cleande.csv",index=False)