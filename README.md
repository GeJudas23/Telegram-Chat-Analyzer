# Telegram Chat Analyzer

Анализатор экспортированных Telegram-переписок. Строит облако слов, интерактивный график сообщений по дням и выводит статистику по пользователям.

## Возможности

- Парсинг JSON-экспорта из Telegram Desktop
- Генерация облака слов с фильтрацией русских стоп-слов
- Интерактивный график количества сообщений по дням (Plotly)
- Статистика сообщений по каждому участнику чата

## Установка

Проект использует [uv](https://docs.astral.sh/uv/) для управления зависимостями.

1. Установите uv (если ещё не установлен):

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Клонируйте репозиторий и установите зависимости:

```bash
git clone <url-репозитория>
cd message_analyse
uv sync
```

## Подготовка данных

1. Откройте **Telegram Desktop**
2. Перейдите в нужный чат
3. Нажмите `...` > **Экспорт истории чата**
4. Выберите формат **JSON** (Machine-readable JSON)
5. Поместите полученный `result.json` в папку `data/`

## Запуск

```bash
uv run python main.py
```

## Результаты

После запуска в папке `output/` появятся:

| Файл | Описание |
|------|----------|
| `wordcloud.png` | Облако наиболее частых слов |
| `messages_per_day.html` | Интерактивный график сообщений по дням |

В консоль выводится количество сообщений от каждого участника.

## Структура проекта

```
message_analyse/
├── analyzer/
│   ├── parser.py          # Загрузка и парсинг JSON
│   ├── stats.py           # Статистика и графики (Plotly)
│   └── text_analysis.py   # Облако слов (WordCloud + matplotlib)
├── data/
│   └── result.json        # Экспорт чата (не включён в репозиторий)
├── stopwords/
│   └── stopwords.txt      # Список русских стоп-слов
├── output/                # Результаты анализа
├── main.py                # Точка входа
└── pyproject.toml         # Зависимости проекта
```

## Зависимости

- Python >= 3.10
- pandas
- matplotlib
- plotly
- wordcloud
- seaborn
- nltk
- tqdm
