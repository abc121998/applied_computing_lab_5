import pandas as pd
import plotly.express as px

def calculateTotals(df,cols,group=None):
    if group is None:
        return df[cols].sum()
    else:
        return df.groupby(group)[cols].sum().melt(value_name='total_mutations', ignore_index=False)

def describeValues(df,col,group=None):
    if df[col].dtype == 'object':
        return
    if group is None:
        return df[col].describe()
    else:
        return df.groupby(group)[col].describe()

def buildBarPlot(df,x,y,color=None):
    if color is None:
        return px.bar(df,x=x,y=y)
    else:
        return px.bar(df,x=x,y=y,color=color,barmode='group')

def getSummaryStats(df,cols=[]):
    total_rows = df.size
    return total_rows
