import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def load_stopwords(path: str) -> set:
    with open(path, 'r', encoding='utf-8') as f:
        return set(word.strip().lower() for word in f.readlines())

def generate_wordcloud(df: pd.DataFrame, stopwords_path: str, output_path: str):
    stopwords = load_stopwords(stopwords_path)

    all_text = " ".join(df["text"].astype(str).tolist()).lower()

    words = [word for word in all_text.split() if word.isalpha() and word not in stopwords]
    freq_text = " ".join(words)

    wordcloud = WordCloud(
        width=1600,
        height=800,
        background_color="white",
        collocations=False,
        max_words=200
    ).generate(freq_text)

    plt.figure(figsize=(20, 10))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
