import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Set page config
st.set_page_config(page_title="Top Rated Movies Analysis", page_icon="🎬", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('top_rated_movies.csv')
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['release_year'] = df['release_date'].dt.year
    return df

df = load_data()

# Title
st.title("🎬 Top Rated Movies Data Analysis Dashboard")

# Sidebar for filters
st.sidebar.header("Filters")

# Year range filter
min_year = int(df['release_year'].min())
max_year = int(df['release_year'].max())
year_range = st.sidebar.slider("Release Year Range", min_year, max_year, (min_year, max_year))

# Vote average filter
min_vote = float(df['vote_average'].min())
max_vote = float(df['vote_average'].max())
vote_range = st.sidebar.slider("Vote Average Range", min_vote, max_vote, (min_vote, max_vote))

# Language filter
languages = df['original_language'].unique()
selected_languages = st.sidebar.multiselect("Original Language", languages, default=languages[:5])

# Popularity filter
pop_range = st.sidebar.slider("Popularity Range", float(df['popularity'].min()), float(df['popularity'].max()), (0.0, 100.0))

# Apply filters
filtered_df = df[
    (df['release_year'] >= year_range[0]) &
    (df['release_year'] <= year_range[1]) &
    (df['vote_average'] >= vote_range[0]) &
    (df['vote_average'] <= vote_range[1]) &
    (df['original_language'].isin(selected_languages)) &
    (df['popularity'] >= pop_range[0]) &
    (df['popularity'] <= pop_range[1])
]

# Main content
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Movies", len(filtered_df))
with col2:
    st.metric("Average Rating", f"{filtered_df['vote_average'].mean():.2f}")
with col3:
    st.metric("Average Popularity", f"{filtered_df['popularity'].mean():.2f}")

# Data Overview
st.header("Data Overview")
st.dataframe(filtered_df.head(10))

# Basic Statistics
st.header("Basic Statistics")
st.write(filtered_df.describe())

# Visualizations
st.header("Visualizations")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribution of Vote Averages")
    fig, ax = plt.subplots()
    sns.histplot(filtered_df['vote_average'], bins=20, ax=ax)
    st.pyplot(fig)

with col2:
    st.subheader("Distribution of Popularity")
    fig, ax = plt.subplots()
    sns.histplot(filtered_df['popularity'], bins=20, ax=ax)
    st.pyplot(fig)

# Release Year Distribution
st.subheader("Movies Released by Year")
year_counts = filtered_df['release_year'].value_counts().sort_index()
fig = px.bar(x=year_counts.index, y=year_counts.values, labels={'x':'Year', 'y':'Number of Movies'})
st.plotly_chart(fig)

# Language Distribution
st.subheader("Movies by Original Language")
lang_counts = filtered_df['original_language'].value_counts()
fig = px.pie(values=lang_counts.values, names=lang_counts.index, title="Language Distribution")
st.plotly_chart(fig)

# Scatter Plot: Vote Average vs Popularity
st.subheader("Vote Average vs Popularity")
fig = px.scatter(filtered_df, x='vote_average', y='popularity', hover_data=['title'], title="Rating vs Popularity")
st.plotly_chart(fig)

# Top 10 Movies by Vote Average
st.header("Top 10 Movies by Vote Average")
top_movies = filtered_df.nlargest(10, 'vote_average')[['title', 'vote_average', 'release_year', 'original_language']]
st.dataframe(top_movies)

# Top 10 Movies by Popularity
st.header("Top 10 Movies by Popularity")
top_popular = filtered_df.nlargest(10, 'popularity')[['title', 'popularity', 'vote_average', 'release_year']]
st.dataframe(top_popular)

# Correlation Heatmap
st.header("Correlation Analysis")
numeric_cols = ['vote_average', 'vote_count', 'popularity', 'release_year']
corr = filtered_df[numeric_cols].corr()
fig, ax = plt.subplots()
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown("Data source: Top Rated Movies Dataset")