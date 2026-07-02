import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_style("whitegrid")
sns.set_context("notebook")

plt.rcParams['figure.titlesize'] = 24
plt.rcParams['axes.titlesize'] = 15
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['legend.fontsize'] = 10


df = pd.read_csv("disney_plus_shows.csv")

df['director'] = df['director'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')

if 'actors' in df.columns:
    df['actors'] = df['actors'].fillna('Unknown')

df['rated'] = df['rated'].fillna('Not Rated')

df.drop_duplicates(inplace=True)

df['year_num'] = pd.to_numeric(
    df['year'].astype(str).str.extract(r'(\d{4})')[0],
    errors='coerce'
)

total_records = len(df)

total_movies = len(df[df['type'].str.lower() == 'movie'])

total_series = len(df[df['type'].str.lower() == 'series'])

total_episodes = len(df[df['type'].str.lower() == 'episode'])

avg_imdb = round(df['imdb_rating'].fillna(0).mean(), 2)

common_rating = df['rated'].mode()[0]

fig, axes = plt.subplots(
    3,
    3,
    figsize=(24, 18),
    constrained_layout=True,
    facecolor='white'
)

fig.suptitle(
    "DISNEY+ DATA ANALYSIS DASHBOARD",
    fontsize=28,
    fontweight='bold'
)

for row in axes:
    for ax in row:
        ax.set_facecolor('#F8F9FA')
        ax.grid(alpha=0.3)

sns.countplot(
    data=df,
    x='type',
    order=df['type'].value_counts().index,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Movies vs Series")
axes[0, 0].set_xlabel("Content Type")
axes[0, 0].set_ylabel("Count")

top_country = df['country'].value_counts().head(10)

sns.barplot(
    x=top_country.values,
    y=top_country.index,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Top 10 Countries")
axes[0, 1].set_xlabel("Count")
axes[0, 1].set_ylabel("Country")


top_ratings = df['rated'].value_counts().head(10)

sns.barplot(
    x=top_ratings.values,
    y=top_ratings.index,
    ax=axes[0, 2]
)

axes[0, 2].set_title("Top Content Ratings")
axes[0, 2].set_xlabel("Count")
axes[0, 2].set_ylabel("Rating")

year_data = (
    df['year_num']
    .dropna()
    .astype(int)
    .value_counts()
    .sort_index()
)

axes[1, 0].plot(
    year_data.index,
    year_data.values,
    marker='o',
    linewidth=2
)

axes[1, 0].set_title("Content Growth by Year")
axes[1, 0].set_xlabel("Release Year")
axes[1, 0].set_ylabel("Count")

genres = (
    df['genre']
    .fillna('Unknown')
    .str.split(',')
    .explode()
    .str.strip()
)

top_genres = genres.value_counts().head(10)

sns.barplot(
    x=top_genres.values,
    y=top_genres.index,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Top Genres")
axes[1, 1].set_xlabel("Count")
axes[1, 1].set_ylabel("Genre")

type_counts = df['type'].value_counts()

axes[1, 2].pie(
    type_counts.values,
    labels=type_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    radius=0.85,
    pctdistance=0.75,
    labeldistance=1.05
)

axes[1, 2].set_title("Content Percentage")

top_years = (
    df['year_num']
    .dropna()
    .astype(int)
    .value_counts()
    .head(10)
)

sns.barplot(
    x=top_years.index.astype(str),
    y=top_years.values,
    ax=axes[2, 0]
)

axes[2, 0].set_title("Top Release Years")
axes[2, 0].set_xlabel("Year")
axes[2, 0].set_ylabel("Count")
axes[2, 0].tick_params(axis='x', rotation=45)

country_share = df['country'].value_counts().head(5)

axes[2, 1].pie(
    country_share.values,
    labels=country_share.index,
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.7,
    labeldistance=1.15,
    wedgeprops={
        'edgecolor': 'black',
        'linewidth': 1
    }
)

axes[2, 1].set_title("Top 5 Countries Share")

axes[2, 2].axis('off')

summary_text = (
    f"Total Records     : {total_records}\n\n"
    f"Total Movies      : {total_movies}\n\n"
    f"Total Series      : {total_series}\n\n"
    f"Total Episodes    : {total_episodes}\n\n"
    f"Avg IMDB Rating   : {avg_imdb}\n\n"
    f"Common Rating     : {common_rating}"
)

axes[2, 2].text(
    0.5,
    0.5,
    summary_text,
    ha='center',
    va='center',
    fontsize=12,
    fontweight='bold',
    bbox=dict(
        boxstyle='round,pad=1.2',
        facecolor='#D6EAF8',
        edgecolor='#3498DB',
        linewidth=2
    )
)

axes[2, 2].set_title(
    "Project Summary",
    pad=20
)
plt.show()
