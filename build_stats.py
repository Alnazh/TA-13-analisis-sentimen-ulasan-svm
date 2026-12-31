"""Buat data grafik dan WordCloud untuk halaman web. Jalankan sekali jika data berubah."""
import json
from collections import Counter

import pandas as pd
from wordcloud import WordCloud

from preprocess import bersihkan

data = pd.read_csv("data/reviews.csv").drop_duplicates().dropna()
data["clean"] = data["reviews"].apply(bersihkan)
stats = {}

for value, name in [(1, "positif"), (0, "negatif")]:
    subset = data[data["label"] == value]
    words = [word for word in " ".join(subset["clean"]).split() if word != "nya"]
    stats[name] = {"total": len(subset), "top": Counter(words).most_common(8)}
    cloud = WordCloud(width=800, height=480, background_color="white", stopwords={"nya"},
                      collocations=False, random_state=42)
    cloud.generate(" ".join(words)).to_file(f"static/img/wordcloud_{name}.png")

with open("static/stats.json", "w", encoding="utf-8") as file:
    json.dump(stats, file)
