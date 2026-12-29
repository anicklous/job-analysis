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

## Landing Page
st.title("An Analysis of National and State-Level Employment Trends")

## Data Source Page

series = {
    "NE Information Emp" : "SMS31000005000000001",
    "NE Financial Activities Emp" : "SMS31000005500000001",
    "NE Professional and Business Services Emp": "SMS31000006000000001",
    "NE Private Education and Health Services Emp" : "SMS31000006500000001",
    "NE Government Emp" : "SMS31000009000000001",
    "Linclon Unemp Rate" : "LAUMT313070000000003",
    "Lincoln Employment" : "LAUMT313070000000005",
    "Omaha Unemp Rate" : "LAUMT313654000000003",
    "Omaha Employment" : "LAUMT313654000000005",
    "NE Unemp Rate" : "LAUST310000000000003",
    "NE Employment" : "LAUST310000000000005",
    "US Total Nonfarm Hires" : "JTS000000000000000HIL",
    "US Total Nonfarm Layoffs" : "JTS000000000000000LDL",
    "US Total Private Openings" : "JTS100000000000000JOL",
    "US Professional and Business Services Openings" : "JTS540099000000000JOL",
    "US Private Education and Health Services Openings" : "JTS600000000000000JOL",
    "US Government Openings" : "JTS900000000000000JOL"
}

st.header(":blue[BLS Data Series]")
st.table(series.items())

st.link_button(":blue[View original data source]",
               "https://data.bls.gov/toppicks?survey=bls")

st.link_button(":blue[BLS Public API Key]",
               "https://www.bls.gov/developers/api_signature_v2.htm")

x = datetime.datetime.now()

st.caption(f"All data are updated monthly; current through {x.strftime('%B')} {x.strftime('%Y')}.")