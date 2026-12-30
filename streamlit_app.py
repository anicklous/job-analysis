import streamlit as st
import pandas as pd
import numpy as np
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
#csvs file names shorten (un)employment to 'emp'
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

#a subset of csv data focusing on job openings in specific sectors
IndustryData = {
    "1. Government" : csvs['US Government Openings'],
    "2. Professional and Business Services" : csvs['US Professional and Business Services Openings'],
    "3. Education and Health Services" : csvs['US Private Education and Health Services Openings']}

#combines IndustryData into one dataset for visualization purposes
IndustryData = pd.concat([df.assign(industry=name) for name, df in IndustryData.items()],
                         ignore_index=True)

#a subset of csv data focusing on local/NE data
LocalData = {
    "NE Total Employment" : csvs['NE Employment'],
    "NE Unemployment Rate" : csvs['NE Unemp Rate'],
    "Omaha Total Employment" : csvs['Omaha Employment'],
    "Omaha Unemployment Rate" : csvs['Omaha Unemp Rate'],
    "Lincoln Total Employment" : csvs['Lincoln Employment'],
    "Lincoln Unemployment Rate" : csvs['Lincoln Unemp Rate']
    }

#rename the 'value' column in each dataframe
LocalData = {name: df.rename(columns={'value': name}) for name, df in LocalData.items()}

#merge all dataframes on 'year' and 'month'
LocalDataFrame = pd.concat([df.set_index(['year', 'month'])[name] for 
                            name, df in 
                            LocalData.items()], axis=1).reset_index()

#drops all '-' values and drops NAs
LocalDataFrame = LocalDataFrame.loc[(LocalDataFrame != '-').all(axis=1)]
LocalDataFrame = LocalDataFrame.dropna()

#reclasses rate columns as float types
LocalDataFrame['NE Unemployment Rate'] = LocalDataFrame['NE Unemployment Rate'].astype(float)
LocalDataFrame['Omaha Unemployment Rate'] = LocalDataFrame['Omaha Unemployment Rate'].astype(float)
LocalDataFrame['Lincoln Unemployment Rate'] = LocalDataFrame['Lincoln Unemployment Rate'].astype(float)

#reclasses employment columns as int types
LocalDataFrame['NE Total Employment'] = LocalDataFrame['NE Total Employment'].astype(int)
LocalDataFrame['Omaha Total Employment'] = LocalDataFrame['Omaha Total Employment'].astype(int)
LocalDataFrame['Lincoln Total Employment'] = LocalDataFrame['Lincoln Total Employment'].astype(int)

#resets the index after deleting values
LocalDataFrame = LocalDataFrame.reset_index()

#initializes button session states
if "big_picture" not in st.session_state:
    st.session_state.big_picture = False

if "regional_analysis" not in st.session_state:
    st.session_state.regional_analysis = False

if "industry_analysis" not in st.session_state:
    st.session_state.industry_analysis = False

if "data_source" not in st.session_state:
    st.session_state.data_source = False

#opens the button sections; closes all others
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

## Landing Page

st.title("An Analysis of :red[National], :red[State], and :red[Locality-Level] Employment Trends")
st.write("A ten-year examination of employment data across the United States, Nebraska, Omaha, NE, and Lincoln, NE")
st.caption("Source: Bureau of Labor Statistics")

## Big Picture

#keeps the section visible while interacting with the visual
if st.session_state.big_picture:

    st.subheader(":red[Total US Private Industry Job Openings (Thousands)]")

    #layout
    a,b,c = st.columns(3)

    a.metric("Current",
                csvs['US Total Private Openings']['value'][0], format = "%,d")

    b.metric("Last Month",
            csvs['US Total Private Openings']['value'][1], delta = 
            csvs['US Total Private Openings']['value'][0] -
            csvs['US Total Private Openings']['value'][1],
            delta_color = "gray",
            format = "%,d")

    c.metric("Last Year",
            csvs['US Total Private Openings']['value'][12], delta = 
            csvs['US Total Private Openings']['value'][0] -
            csvs['US Total Private Openings']['value'][12],
            delta_color = "gray",
            format = "%,d")

    st.subheader(":red[Total US Nonfarm Hires and Layoffs]")

    with st.container():
        data = st.selectbox("Data", BigData.keys())
        year = st.select_slider("Year", csvs['US Total Nonfarm Hires']['year'].unique())
        st.bar_chart(data = BigData[data].query("year == @year"),
                    x = "month",
                    y = "value",
                    x_label = "Month",
                    y_label = "Thousands of Employees",
                    color = '#AD0000',
                    height = 500)

## Regional Analysis

if st.session_state.regional_analysis:

    st.subheader(":red[Nebraska Employment Composition]")

    a,b,c = st.columns(3)

    a.write("Current")

    a.metric("Total Employed",
            LocalDataFrame['NE Total Employment'][0], border = True, format = "compact")

    a.metric("Percentage Omaha",
            (LocalDataFrame['Omaha Total Employment'][0]
            /
            LocalDataFrame['NE Total Employment'][0]), 
            border = True,
            format = "percent")

    a.metric("Percentage Lincoln",
            (LocalDataFrame['Lincoln Total Employment'][0] 
            /
            LocalDataFrame['NE Total Employment'][0]),
            border = True,
            format = "percent")

    b.write("Five Years Ago")

    b.metric("Total Employed",
            LocalDataFrame['NE Total Employment'][60], border = True, format = "compact")

    b.metric("Percentage Omaha",
            (LocalDataFrame['Omaha Total Employment'][60]
            /
            LocalDataFrame['NE Total Employment'][60]), 
            border = True,
            format = "percent")

    b.metric("Percentage Lincoln",
            (LocalDataFrame['Lincoln Total Employment'][60] 
            /
            LocalDataFrame['NE Total Employment'][60]),
            border = True,
            format = "percent")

    c.write("Nine Years Ago")

    c.metric("Total Employed",
            LocalDataFrame['NE Total Employment'][108], border = True, format = "compact")

    c.metric("Percentage Omaha",
            (LocalDataFrame['Omaha Total Employment'][108]
            /
            LocalDataFrame['NE Total Employment'][108]), 
            border = True,
            format = "percent")

    c.metric("Percentage Lincoln",
            (LocalDataFrame['Lincoln Total Employment'][108] 
            /
            LocalDataFrame['NE Total Employment'][108]),
            border = True,
            format = "percent")

    #pivots 'wide' data to 'long'
    UnempChart = LocalDataFrame.melt(
    id_vars=['year', 'month'],
    value_vars=['NE Unemployment Rate',
                'Omaha Unemployment Rate',
                'Lincoln Unemployment Rate'],
    var_name='location',
    value_name='rate')

    #deletes extra location text
    UnempChart['location'] = UnempChart['location'].str.replace(' Unemployment Rate', '', regex=False)

    st.subheader(":red[Unemployment Rate Over Time]")

    #line chart

    with st.container():
        year = st.select_slider("Year", UnempChart['year'].unique())
        st.line_chart(data = UnempChart.query("year == @year"),
                    x = 'month',
                    y = 'rate',
                    x_label = 'Month',
                    y_label = 'Unemployment Rate (%)',
                    color = 'location',
                    height = 500)

    #scatterplot

    st.subheader(":red[Unemployment Rate Correlations]")

    st.scatter_chart(data = LocalDataFrame,
                     x = 'NE Unemployment Rate',
                     y = ['Omaha Unemployment Rate', 'Lincoln Unemployment Rate'],
                     x_label = "State Rate (%)",
                     y_label = "City Rate (%)",
                     size = 50)

    st.subheader(":red[Nebraska Employment Summary]")
    st.write(LocalDataFrame[['year','month',
                             'NE Total Employment', 
                             'NE Unemployment Rate', 
                             'Omaha Total Employment', 
                             'Omaha Unemployment Rate', 
                             'Lincoln Total Employment', 
                             'Lincoln Unemployment Rate']])

## Industry Analysis

if st.session_state.industry_analysis:

    st.subheader(":red[Nebraska Employment Metrics]")

    #callout cards

    #layout
    a,b,c = st.columns(3)

    c.write("**Education and Health Services**")

    c.metric("Current",
            csvs['NE Private Education and Health Services Emp']['value'][0], border = True)
    
    c.metric("Last Month",
            csvs['NE Private Education and Health Services Emp']['value'][1],
            delta = 
            round(csvs['NE Private Education and Health Services Emp']['value'][0]
            -
            csvs['NE Private Education and Health Services Emp']['value'][1],2),
            delta_color = "gray", border = True)
    
    c.metric("Last Year",
            csvs['NE Private Education and Health Services Emp']['value'][12],
            delta = 
            round(csvs['NE Private Education and Health Services Emp']['value'][0]
            -
            csvs['NE Private Education and Health Services Emp']['value'][12],2),
            delta_color = "gray", border = True)
    
    c.metric("Five Years Ago",
            csvs['NE Private Education and Health Services Emp']['value'][60],
            delta = 
            round(csvs['NE Private Education and Health Services Emp']['value'][0]
            -
            csvs['NE Private Education and Health Services Emp']['value'][60],2),
            delta_color = "gray", border = True)

    b.write("**Professional and Business Services**")

    b.metric("Current",
            csvs['NE Professional and Business Services Emp']['value'][0], border = True)
    
    b.metric("Last Month",
            csvs['NE Professional and Business Services Emp']['value'][1],
            delta = 
            round(csvs['NE Professional and Business Services Emp']['value'][0]
            -
            csvs['NE Professional and Business Services Emp']['value'][1],2),
            delta_color = "gray", border = True)
    
    b.metric("Last Year",
            csvs['NE Professional and Business Services Emp']['value'][12],
            delta = 
            round(csvs['NE Professional and Business Services Emp']['value'][0]
            -
            csvs['NE Professional and Business Services Emp']['value'][12],2),
            delta_color = "gray", border = True)
    
    b.metric("Five Years Ago",
            csvs['NE Professional and Business Services Emp']['value'][60],
            delta = 
            round(csvs['NE Professional and Business Services Emp']['value'][0]
            -
            csvs['NE Professional and Business Services Emp']['value'][60],2),
            delta_color = "gray", border = True)

    a.write("**Government (Excluding Armed Forces)**")

    a.metric("Current",
            csvs['NE Government Emp']['value'][0], border = True)
    
    a.metric("Last Month",
            csvs['NE Government Emp']['value'][1],
            delta = 
            round(csvs['NE Government Emp']['value'][0]
            -
            csvs['NE Government Emp']['value'][1],2),
            delta_color = "gray", border = True)
    
    a.metric("Last Year",
            csvs['NE Government Emp']['value'][12],
            delta = 
            round(csvs['NE Government Emp']['value'][0]
            -
            csvs['NE Government Emp']['value'][12],2),
            delta_color = "gray", border = True)
    
    a.metric("Five Years Ago",
            csvs['NE Government Emp']['value'][60],
            delta = 
            round(csvs['NE Government Emp']['value'][0]
            -
            csvs['NE Government Emp']['value'][60],2),
            delta_color = "gray", border = True)

    st.caption("*In thousands of employees*")

    #line chart

    st.subheader(":red[US Job Openings by Industry]")

    with st.container():
        year = st.select_slider("Year", csvs['US Government Openings']['year'])
        data = IndustryData.query("year == @year")
        st.line_chart(data = data,
                    x = "month",
                    y = "value",
                    x_label = "Month",
                    y_label = "Job Openings (Thousands)",
                    color = 'industry',
                    height = 500)

## Data Source

if st.session_state.data_source:

    st.subheader(":red[BLS Data Series]")
    st.table(series.items())

    #external resources
    st.link_button(":red[View original data source]",
                "https://data.bls.gov/toppicks?survey=bls")

    st.link_button(":red[BLS Public API Key]",
                "https://www.bls.gov/developers/api_signature_v2.htm")
    
    #update check
    x = datetime.datetime.now()
    st.caption(f"All data are updated monthly; app current through {x.strftime('%B')} {x.strftime('%Y')}.")