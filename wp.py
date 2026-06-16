import streamlit as st
import pandas as pd
import plotly.express as px #visualization (dynamic)
#import matplotlib.pyplot as plt #visualization (static)
#import seaborn as sns #visualization (scientific)

st.title(':::World Population Dashboard:::')

def load_data(file_path):
    data=pd.read_csv(file_path)
    return data

data_path="./world_population.csv"

data=load_data(data_path)

st.sidebar.header("filters")

select_country=st.sidebar.multiselect("Select Country/Territory",options=data["Country/Territory"].unique(),default=data["Country/Territory"].unique())
#select_continent=st.sidebar.multiselect("Select Continent",options=data["Continent"].unique(),default=data["Continent"].unique())

#st.dataframe(data)

filtered_data=data[
    (data["Country/Territory"].isin(select_country))
#   (data["Continent"].isin(select_continent))
]

#st.dataframe(filtered_data)


#key metrics #KPI

#filtered_data['T']

total_population=filtered_data['2022 Population'].sum()
total_population_20=filtered_data['2020 Population'].sum()
growth_rate=filtered_data['Growth Rate'].sum()
world_pop_perc=filtered_data['World Population Percentage'].sum()
#total_area=filtered_data['Area'].sum()
#density=filtered_data['Density (per kmÂ²)'].sum

#key metrics

st.subheader("Key Performance Indicator")
col1,col2,col3,col4=st.columns(4)

with col1:
    st.metric(label="Total Population",value=f"{total_population}")

with col2:
    st.metric(label="Total Population 2020",value=f"{total_population_20}")

with col3:
    st.metric(label="Growth Rate",value=f"{growth_rate}")

with col4:
    st.metric(label="World Population Percentage",value=f"{world_pop_perc}")

#with col5:
#   st.metric(label="Area of",value=f"{area}")

#with col6:
#    st.metric(label="Density (per kmÂ²)",value=f"{density}")

#visualization

col11,col12,col13=st.columns(3)

#branch wise sales

pop_22 = filtered_data.groupby("Country/Territory")["2022 Population"].sum().reset_index()
with col11:
#st.subheader("Country wise population")
    fig_country=px.bar(
    pop_22,
    x="Country/Territory",
    y="2022 Population",
    text="2022 Population",
    title="Country wise population",
    color="Country/Territory"
)

st.plotly_chart(fig_country)

#Population pie chart

pop_pie = filtered_data.groupby("Country/Territory")["2022 Population"].sum().reset_index()
with col12:
#st.subheader("Population pie chart")
    fig_pie=px.pie(
    pop_pie,
    names="Country/Territory",
    values="2022 Population",
    title="Population pie chart",
    color="Country/Territory"
)

st.plotly_chart(fig_pie)

pop_tree = filtered_data.groupby("Country/Territory")["2022 Population"].sum().reset_index()
with col13:
    fig_tree = px.treemap(
    pop_tree,
    path=["Country/Territory"], #hierarchical path
    values="2022 Population",
    title="Population Tree"
)

fig_tree.update_layout(
    width=650,
    height=500,
    margin=dict(t=50,l=25,r=25,b=25)
) 

st.plotly_chart(fig_tree)