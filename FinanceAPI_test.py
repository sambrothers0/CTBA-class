# API Group Project Team 8
# Group Members: Sam Brothers, Alex Farina, Pooja Muthuraj, Ashley Gasswint

# Question/story: How did various companies perform during the COVID-19 pandemic within the entertainment industry?
    # The COVID-19 pandemic significantly impacted numerous companies and industries. One widely discussed industry during the height of the pandemic was the entertainment industry. We selected various groups within entertainment to compare performance to see how well they adapted or not. While planning, we chose various companies hoping to find a range of stocks that adapted well, remained neutral, or struggled to regain footing in a challenging market.

# Data Choices: When we were selecting what companies to pull from yfinance, we wanted to look at a time period where something significant happened in society. In very recent history, we all went through the COVID-19 pandemic, which forced many companies to adapt. The story we wanted to show was the initial impact of that event and how the response to that event impacted the resulting stocks. When picking the companies, we picked Disney ("DIS") and Netflix ("NLFX") as being our predicted high performers. For a neutral option, we chose Sirius XM ("SIRI"), and for companies that we predicted didn't do well during this timeframe we chose Cinemark ("CNK").

# Takeaway:
   # The reader should notice how netflix and roku both maintained growth, while Disney faced some early losses but later recouped to make some gains. Sirius XM and Cinemark both saw their stock value fall compared to pre-pandemic valuation;  Sirius XM managed to stay somewhat constant and Cinemark suffered more.

# Stock in positive = gained valued relative to price at start date
# Stock in negative = lost value compared to start

# AI Assistance: Used AI to help debug and to format our chart output to be more readable

# References
# Rosebrock, A. (2025, March 19). How to download market data with yfinance and python. PythonFinTech.         https://pythonfintech.com/articles/how-to-download-market-data-yfinance-python/ 

# pip install yfinance in terminal
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from dash import Dash, html, dcc, Input, Output, callback
from datetime import datetime

# create Dash app
app = Dash(__name__)
app.title = "Yahoo Finance Entertainment Data Dashboard"

start = datetime(year = 2020, month = 1, day = 1)
end = datetime(year = 2021, month = 6, day = 30)

# Set up plot
company_names = {
    "ROKU": "Roku",
    "DIS": "Disney",
    "CNK": "Cinemark",
    "SIRI": "Sirius XM"
}
tickers = ["DIS", "CNK", "SIRI", "ROKU"]

data = yf.download(
    tickers,
    start,
    end,
    interval = "1wk",
    group_by = "ticker",
    auto_adjust = True,
    progress = False
)
#print(data.head())

for t in tickers:
    # Cumulative percent change from the first observation
    data[t, "cumulative_pct_change"] = (data[t, "Close"] / data[t, "Close"].iloc[0] - 1) * 100
    
#print(data.head())

company_colors = {
    "ROKU": "#662D91",  # Roku Purple
    "DIS":  "#2DEEEA",  # Disney Blue
    "CNK":  "#FF6600",  # Cinemark Orange
    "SIRI": "#2D57EE"   # Sirius XM Cyan/Blue
}

# Create Plotly figure
plotly_fig = go.Figure()

# Add COVID crash highlight
plotly_fig.add_shape(
    type="line",
    x0=datetime(2020, 3, 11), x1=datetime(2020, 3, 11),
    y0=plotly_fig.layout.yaxis.range[0] if plotly_fig.layout.yaxis.range else min([data[t, "cumulative_pct_change"].min() for t in tickers]),
    y1=plotly_fig.layout.yaxis.range[1] if plotly_fig.layout.yaxis.range else max([data[t, "cumulative_pct_change"].max() for t in tickers]),
    line=dict(color="#676767", width=2, dash="dashdot"),
    xref="x", yref="y"
)
# Add WHO Declares Pandemic label
plotly_fig.add_trace(go.Scatter(
    x=[datetime(2020, 3, 4)], #off put of march 11 so the label fits nicely
    y=[max([data[t, "cumulative_pct_change"].max() for t in tickers]) * 0.9],
    text=["WHO declares\npandemic →"],
    mode="text",
    textposition="top left",
    textfont=dict(color="#000000", size=12),
    showlegend=False
))

# Add lines for each ticker
for t in tickers:
    label = f"{company_names[t]} ({t})"
    plotly_fig.add_trace(go.Scatter(
        x=data[t].index,
        y=data[t]["cumulative_pct_change"],
        mode="lines+markers",
        name=label,
    line=dict(color=company_colors[t])
    ))

# Add zero reference line
plotly_fig.add_shape(type="line",
    x0=data[tickers[0]].index[0], x1=data[tickers[0]].index[-1],
    y0=0, y1=0,
    line=dict(color="black", width=2, dash="dash"),
    xref="x", yref="y"
)

plotly_fig.update_layout(
    title="Weekly cumulative percent change in stock closing prices",
    xaxis_title="Date",
    yaxis_title="Cumulative percent change, %",
    legend_title="Company (Ticker)",
    margin=dict(l=80, r=80, t=80, b=80),
    yaxis=dict(tickformat=",.0f", ticksuffix="%")
)

# Layout Dash app
app.layout = html.Div([
    html.H1("Data from Entertainment Stocks", style={"color": "#3B2658",
                                 "fontSize":"20px",
                                 "backgroundColor":"#E898AA"}),

    dcc.Graph(figure=plotly_fig),
    
    html.Br(),
    
    html.H1("Question/story: How did various companies perform during the COVID-19 pandemic within the entertainment industry?", style={"color": "#3B2658",
                                 "fontSize":"20px",
                                 "backgroundColor":"#E898AA"}),
    html.P("The COVID-19 pandemic significantly impacted numerous companies and industries. One widely discussed industry during the height of the pandemic was the entertainment industry. We selected various groups within entertainment to compare performance to see how well they adapted or not. While planning, we chose various companies hoping to find a range of stocks that adapted well, remained neutral, or struggled to regain footing in a challenging market.", style={"border":"1px solid black",
                                                "padding":"20px", 
                                                "margin":"50px"}),

    html.H1("Data Choices:", style={"color": "#3B2658",
                                 "fontSize":"20px",
                                 "backgroundColor":"#E898AA"}),
    html.P("When we were selecting what companies to pull from yfinance, we wanted to look at a time period where something significant happened in society. In very recent history, we all went through the COVID-19 pandemic, which forced many companies to adapt. The story we wanted to show was the initial impact of that event and how the response to that event impacted the resulting stocks. When picking the companies, we picked Disney (DIS) and Netflix (NLFX) as being our predicted high performers. For a neutral option, we chose Sirius XM (SIRI), and for companies that we predicted didn't do well during this timeframe we chose AMC (AMC) and Cinemax (CNK).", style={"border":"1px solid black",
                                                "padding":"20px", 
                                                "margin":"50px"}),

    html.H1("Takeaways:", style={"color": "#3B2658",
                                 "fontSize":"20px",
                                 "backgroundColor":"#E898AA"}),
    html.P("The reader should notice how Netflix and Roku both maintained growth, while Disney faced some early losses but later recouped to make some gains. Sirius XM and Cinemark both saw their stock value fall compared to pre-pandemic valuation;  Sirius XM managed to stay somewhat constant and Cinemark suffered more.", style={"border":"1px solid black",
                                                "padding":"20px", 
                                                "margin":"50px"}),

])

##run the app
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)