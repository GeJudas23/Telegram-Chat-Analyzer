import pandas as pd
import plotly.express as px

def plot_messages_per_day_plotly(df: pd.DataFrame, output_html: str):
    df['day'] = df['date'].dt.date
    counts = df.groupby(['day', 'from']).size().reset_index(name='count')

    fig = px.line(
        counts,
        x='day',
        y='count',
        color='from',
        markers=True,
        title='Количество сообщений по дням',
        labels={'day': 'Дата', 'count': 'Количество сообщений в сутки', 'from': 'Пользователь'}
    )

    fig.update_layout(
        autosize=True,
        legend_title_text='Пользователь',
        font=dict(size=16),
        xaxis=dict(tickangle=45),
        margin=dict(l=40, r=40, t=80, b=80)
    )

    fig.write_html(output_html)


def get_total_messages_per_user(df: pd.DataFrame):
    return df['from'].value_counts()
