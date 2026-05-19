import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sentiment import get_sentiment

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Sentiment Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ---------------- #

df = pd.read_csv("dataset.csv")

# Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# ---------------- SIDEBAR ---------------- #

st.sidebar.markdown("# 📊 Sentiment Dashboard")

st.sidebar.markdown("---")

st.sidebar.markdown("## 🔍 Filters")

brands = df["Brand"].unique()

selected_brand = st.sidebar.selectbox(
    "Select Brand",
    brands
)

brand_df = df[df["Brand"] == selected_brand]

# ---------------- SENTIMENT COUNTS ---------------- #

sentiment_counts = brand_df["Sentiment"].value_counts()

positive = sentiment_counts.get("Positive", 0)
negative = sentiment_counts.get("Negative", 0)
neutral = sentiment_counts.get("Neutral", 0)

total_reviews = len(brand_df)

positive_percent = round((positive / total_reviews) * 100)
negative_percent = round((negative / total_reviews) * 100)
neutral_percent = round((neutral / total_reviews) * 100)

# ---------------- DARK THEME CSS ---------------- #

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #000000;
    color: white;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background-color: #0f0f0f;
    border-right: 1px solid #222;
}

/* TITLE */

.title-text {
    font-size: 58px;
    font-weight: 700;
    color: white;
}

.subtitle {
    color: #9ca3af;
    margin-top: -10px;
    margin-bottom: 30px;
    font-size: 24px;
}

/* CARDS */

.metric-card {
    background: linear-gradient(145deg, #111111, #1a1a1a);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #333;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
    text-align: center;
}

.review-card {
    background: #111111;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #333;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
}

.chart-card {
    background: #111111;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #333;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
}

/* METRIC TEXT */

.big-font {
    font-size: 50px;
    font-weight: bold;
    color: white;
}

.small-font {
    font-size: 24px;
    color: #9ca3af;
}

/* HEADINGS */

h1, h2, h3 {
    color: white;
}

/* DATAFRAME FIX */

[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}

table {
    font-size: 28px !important;
}

th {
    font-size: 30px !important;
}

td {
    font-size: 28px !important;
}
    color: white !important;
}

[data-testid="stDataFrame"] th {
    font-size: 24px !important;
    background-color: #1a1a1a !important;
    color: white !important;
}

[data-testid="stDataFrame"] td {
    background-color: #0b0b0b !important;
    padding: 16px !important;
}

/* INFO BOX */

div[data-baseweb="notification"] {
    background-color: #111111;
    border: 1px solid #333;
    color: white;
    font-size: 22px;
}

/* BLOCK SPACING */

.block-container {
    padding-top: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-thumb {
    background: #444;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.markdown(
    """
    <div class='title-text'>
    📊 Brand Comparison using Sentiment Analysis
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
    Analyze customer reviews and compare sentiment across brands using NLP.
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- TOP METRICS ---------------- #

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class='metric-card'>
        <h3>😊 Positive</h3>
        <div class='big-font'>{positive_percent}%</div>
        <div class='small-font'>{positive} Reviews</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='metric-card'>
        <h3>😡 Negative</h3>
        <div class='big-font'>{negative_percent}%</div>
        <div class='small-font'>{negative} Reviews</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='metric-card'>
        <h3>😐 Neutral</h3>
        <div class='big-font'>{neutral_percent}%</div>
        <div class='small-font'>{neutral} Reviews</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='metric-card'>
        <h3>💬 Total Reviews</h3>
        <div class='big-font'>{total_reviews}</div>
        <div class='small-font'>{selected_brand}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- MAIN LAYOUT ---------------- #

left_col, right_col = st.columns([1.7, 1])

# ---------------- LEFT SIDE ---------------- #

with left_col:

    st.markdown("""
    <div class='review-card'>
    <h2 style='font-size:38px;'>📝 Customer Reviews</h2>
    """, unsafe_allow_html=True)

    # Create custom styled dataframe

    display_df = brand_df.copy()

    # Increase index starting from 1
    display_df.index = range(1, len(display_df) + 1)

    # Rename columns
    display_df.columns = ["Brand", "Review", "Sentiment"]

    # Style dataframe
    styled_df = (
        display_df.style
        .set_properties(**{
            'background-color': '#0b0b0b',
            'color': 'white',
            'font-size': '28px',
            'border-color': '#333',
            'padding': '18px',
            'text-align': 'left'
        })
        .set_table_styles([
            {
                'selector': 'th',
                'props': [
                    ('background-color', '#111111'),
                    ('color', 'white'),
                    ('font-size', '30px'),
                    ('padding', '20px'),
                    ('border', '1px solid #444')
                ]
            },
            {
                'selector': 'td',
                'props': [
                    ('border', '1px solid #333')
                ]
            }
        ])
    )

    st.table(styled_df)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- RIGHT SIDE ---------------- #

with right_col:

    st.markdown("""
    <div class='chart-card'>
    <h2>📈 Sentiment Distribution</h2>
    """, unsafe_allow_html=True)

    fig, ax = plt.subplots(figsize=(6, 6))

    colors = ['#22c55e', '#f59e0b', '#ef4444']

    ax.pie(
        [positive, neutral, negative],
        labels=["Positive", "Neutral", "Negative"],
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        textprops={'color': 'white', 'fontsize': 18}
    )

    # Donut effect
    centre_circle = plt.Circle((0, 0), 0.60, fc='#111111')
    fig.gca().add_artist(centre_circle)

    fig.patch.set_facecolor('#111111')
    ax.set_facecolor('#111111')

    ax.axis('equal')

    st.pyplot(fig)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ---------------- #

st.markdown("<br>", unsafe_allow_html=True)

st.info("""
ℹ️ This dashboard uses NLP-based sentiment analysis to classify customer reviews as Positive, Neutral, or Negative.
""")