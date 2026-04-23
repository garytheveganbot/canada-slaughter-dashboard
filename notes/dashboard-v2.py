import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Canada Slaughter Stats", layout="wide")

st.title("🏭 Canada Farmed Animal Slaughter 2024")
st.markdown("**863M+ land animals killed** (~2.4M/day). Data: StatsCan via Animal Justice. No welfare laws.")

@st.cache_data
def load_data():
    data = {
        'Species': [
            'Meat Chickens', 'Egg Hens & Breeding Chickens', 'Pigs', 'Turkeys', 
            'Ducks & Geese', 'Adult Cows', 'Sheep & Lambs', 'Rabbits', 
            'Calves', 'Goats', 'Wild Boars', 'Bison', 'Elk', 'Horses', 'Deer'
        ],
        'Slaughtered': [
            785032125, 27090980, 21260368, 19831923, 6188362, 3162968, 
            595207, 371673, 186362, 99589, 11126, 1803, 1666, 843, 2024
        ]
    }
    df = pd.DataFrame(data)
    df['Daily Avg'] = df['Slaughtered'] / 365.25
    df['Pct Total'] = df['Slaughtered'] / df['Slaughtered'].sum() * 100
    return df

df = load_data()

col1, col2, col3 = st.columns(3)
total = df['Slaughtered'].sum()
with col1:
    st.metric("Total 2024", f"{total:,.0f}")
with col2:
    st.metric("Daily Average", f"{total/365.25:,.0f}")
with col3:
    st.metric("Top Species", "Meat Chickens (91%)")

fig_pie = px.pie(df.head(10), values='Slaughtered', names='Species', title="Top 10 Species Breakdown")
fig_pie.update_traces(textposition='inside', textinfo='percent+label')
st.plotly_chart(fig_pie, use_container_width=True)

fig_bar = px.bar(df.sort_values('Slaughtered', ascending=True), x='Slaughtered', y='Species', orientation='h', 
                 title="All Species (log scale)", log_x=True)
st.plotly_chart(fig_bar, use_container_width=True)

st.subheader("Raw Data")
st.dataframe(df.style.format({'Slaughtered': '{:,.0f}', 'Daily Avg': '{:,.0f}'}))

st.markdown("""
### Context
- No federal on-farm welfare laws.
- Industry self-codes permit cages, mutilations.
- Demand: Federal Animal Welfare Act.
Sources: [Animal Justice](https://animaljustice.ca/blog/2024-canadian-slaughter-statistics-canada-killed-863-million-land-animals), StatsCan.
""")
