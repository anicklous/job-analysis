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

#lists months chronologically
order = ['January','February','March',
         'April','May','June',
         'July','August','September',
         'October','November','December']

#loops through each dataframe in the dataframes dictionary and orders the 'month' categories chronologically (useful for visualizations)
for df in csvs.values():
    df['periodName'] = pd.Categorical(df['periodName'], categories=order, ordered=True)

#loops through each dataframe in the dataframes dictionary and categorizes 'year'
for df in csvs.values():
    df['year'] = pd.Categorical(df['year'], ordered=True)
    df['year'] = df['year'].astype(str)

## Landing Page / Overview

st.title("An Analysis of :red[National], :red[State], and :red[Locality-Level] Employment Trends")
st.write("A ten-year comparison of employment data across the United States, Nebraska, Omaha, NE, and Lincoln, NE")

st.line_chart(data = csvs['US Government Openings'],
              x = "periodName",
              y = "value",
              x_label = "Month",
              y_label = "US Government Job Openings",
              color = 'year',
              height = 500)


## Regional Analysis

if st.sidebar.button(":red[Regional Analysis]"):

    st.write("hello")

## Industry Analysis

if st.sidebar.button(":red[Industry Analysis]"):

    st.write("hello")

## Data Source

if st.sidebar.button(":red[Data Source]"):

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