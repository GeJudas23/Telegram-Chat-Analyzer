from analyzer.parser import load_messages
from analyzer.text_analysis import generate_wordcloud
from analyzer.stats import plot_messages_per_day_plotly, get_total_messages_per_user

if __name__ == "__main__":
    INPUT_PATH = "data/result.json"
    STOPWORDS_PATH = "stopwords/stopwords.txt"
    OUTPUT_WORDCLOUD = "output/wordcloud.png"
    OUTPUT_HTML = "output/messages_per_day.html"


    print("Загружаем сообщения...")
    df = load_messages(INPUT_PATH)

    print("Создаём облако слов...")
    generate_wordcloud(df, STOPWORDS_PATH, OUTPUT_WORDCLOUD)

    print("Создаём график количества сообщений по дням...")
    plot_messages_per_day_plotly(df, OUTPUT_HTML)
    print(f"Интерактивный график сохранён в {OUTPUT_HTML}")

    print("Статистика сообщений по пользователям:")
    stats = get_total_messages_per_user(df)
    print(stats.to_string())

    print(f"Облако слов сохранено: {OUTPUT_WORDCLOUD}")
