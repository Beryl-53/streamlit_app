# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# ----------------------------
# Load and prepare the dataset
# ----------------------------
st.title("CORD-19 Data Explorer (Sample Dataset)")
st.write("Explore COVID-19 research papers using a sample metadata.csv")

@st.cache_data
def load_data():
    df = pd.read_csv('data/metadata.csv')
    df.drop_duplicates(inplace=True)
    df['title'] = df['title'].fillna('No Title')
    df['abstract'] = df['abstract'].fillna('No Abstract')
    df['publish_time'] = pd.to_datetime(df['publish_time', 'title', 'views'])
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))
    return df

df = load_data()

# ----------------------------
# Show raw data
# ----------------------------
if st.checkbox("Show raw data"):
    st.write(df.head(20))

# ----------------------------
# Filter by year range
# ----------------------------
min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
st.write(f"Number of papers in selected range: {len(filtered_df)}")

# ----------------------------
# Publications per year chart
# ----------------------------
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, palette="viridis", ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# ----------------------------
# Top journals chart
# ----------------------------
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, palette="magma", ax=ax2)
ax2.set_xlabel("Number of Papers")
ax2.set_ylabel("Journal")
st.pyplot(fig2)

# ----------------------------
# Word cloud of paper titles
# ----------------------------
st.subheader("Word Cloud of Paper Titles")
all_words = ' '.join(filtered_df['title'].astype(str)).lower()
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_words)
fig3, ax3 = plt.subplots(figsize=(15,7))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# ----------------------------
# Search papers by keyword
# ----------------------------
st.subheader("Search Papers by Keyword")
keyword = st.text_input("Enter a keyword (e.g., vaccine)")
if keyword:
    result = df[df['title'].str.contains(keyword, case=False, na=False)]
    st.write(f"Found {len(result)} papers")
    st.write(result[['title','journal','publish_time']].head(20))
