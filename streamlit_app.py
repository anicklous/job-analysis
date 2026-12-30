import streamlit as st
import pandas as pd
import glob
import os
import datetime

## Importing Data

#creates an empty dictionary to store the data used in this project
csvs = {}

#reads every CSV in the main repo and adds the files to the dictionary above
for file in glob.glob("*.csv"):
    name = os.path.splitext(os.path.basename(file))[0]
    csvs[name] = pd.read_csv(file)

## Global Variables/ rules

#a dictionary to be reused across buttons
series = {
    "NE Professional and Business Services Employment": "SMS31000006000000001",
    "NE Private Education and Health Services Employment" : "SMS31000006500000001",
    "NE Government Employment" : "SMS31000009000000001",
    "NE Unemployment Rate" : "LAUST310000000000003",
    "NE Total Employment" : "LAUST310000000000005",
    "Linclon Unemployment Rate" : "LAUMT313070000000003",
    "Lincoln Total Employment" : "LAUMT313070000000005",
    "Omaha Unemployment Rate" : "LAUMT313654000000003",
    "Omaha Total Employment" : "LAUMT313654000000005",
    "US Total Nonfarm Hires" : "JTS000000000000000HIL",
    "US Total Nonfarm Layoffs" : "JTS000000000000000LDL",
    "US Total Private Openings" : "JTS100000000000000JOL",
    "US Professional and Business Services Openings" : "JTS540099000000000JOL",
    "US Private Education and Health Services Openings" : "JTS600000000000000JOL",
    "US Government Openings" : "JTS900000000000000JOL"
}
    
#loops through each dataframe in the csvs dictionary and categorizes 'year'
for df in csvs.values():
    df['year'] = pd.Categorical(df['year'], ordered=True)
    df['year'] = df['year'].astype(str)

#lists months chronologically
order = ['January','February','March',
         'April','May','June',
         'July','August','September',
         'October','November','December']

#loops through each dataframe in the csvs dictionary and orders the 'month' categories chronologically (useful for visualizations)
for df in csvs.values():
    df['periodName'] = pd.Categorical(df['periodName'], categories=order, ordered=True)

    #renames the periodName column to 'month' and drops column with the old name
    df['month'] = df['periodName']
    df = df.drop(columns = 'periodName', inplace = True)

#a subset of csv data focusing on aggregate hiring and layoff figures
BigData = {
    "Hires" : csvs['US Total Nonfarm Hires'], 
    "Layoffs" : csvs['US Total Nonfarm Layoffs']}

#initializes the session states
if "big_picture" not in st.session_state:
    st.session_state.big_picture = False

if "regional_analysis" not in st.session_state:
    st.session_state.regional_analysis = False

if "industry_analysis" not in st.session_state:
    st.session_state.industry_analysis = False

if "data_source" not in st.session_state:
    st.session_state.data_source = False

#opens the sections
if st.sidebar.button(":red[Big Picture]"):
    st.session_state.big_picture = True
    st.session_state.regional_analysis = False
    st.session_state.industry_analysis = False
    st.session_state.data_source = False

if st.sidebar.button(":red[Regional Analysis]"):
    st.session_state.regional_analysis = True
    st.session_state.big_picture = False
    st.session_state.industry_analysis = False
    st.session_state.data_source = False


if st.sidebar.button(":red[Industry Analysis]"):
    st.session_state.industry_analysis = True
    st.session_state.big_picture = False
    st.session_state.regional_analysis = False
    st.session_state.data_source = False

if st.sidebar.button(":red[Data Source]"):
    st.session_state.data_source = True
    st.session_state.big_picture = False
    st.session_state.regional_analysis = False
    st.session_state.industry_analysis = False

## Landing Page / Overview

st.title("An Analysis of :red[National], :red[State], and :red[Locality-Level] Employment Trends")
st.write("A ten-year examination of employment data across the United States, Nebraska, Omaha, NE, and Lincoln, NE")

## Big Picture

#keeps the section visible after subsequent reruns
if st.session_state.big_picture:

    st.header(":red[Total Nonfarm Hires and Layoffs in the US]")

    with st.container():
        data = st.selectbox("Data", BigData.keys())
        year = st.select_slider("Year", csvs['US Total Nonfarm Hires']['year'])
        st.bar_chart(data = BigData[data].query("year == @year"),
                    x = "month",
                    y = "value",
                    x_label = "Month",
                    y_label = "Thousands of Employees",
                    color = '#AD0000',
                    height = 500)

## Regional Analysis

if st.session_state.regional_analysis:

    st.write("hello")

## Industry Analysis

if st.session_state.industry_analysis:

    st.write("hello")

## Data Source

if st.session_state.data_source:

    st.header(":red[BLS Data Series]")
    st.table(series.items())

    #external resources
    st.link_button(":red[View original data source]",
                "https://data.bls.gov/toppicks?survey=bls")

    st.link_button(":red[BLS Public API Key]",
                "https://www.bls.gov/developers/api_signature_v2.htm")
    
    #update check
    x = datetime.datetime.now()
    st.caption(f"All data are updated monthly; app current through {x.strftime('%B')} {x.strftime('%Y')}.")