import pandas as pd
import plotly.express as px
import argparse


def getCounts(df,col,group=None):
    if group is None:
        return df[col].value_counts()
    else:
        return df.groupby([group]+col).count()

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

def buildBoxPlot(df,col,group=None):
    if group is None:
        return px.box(df,x=col)
    else:
        return px.box(df,x=col,color=group)

def createReport(file_name,kind,html_name):
    if kind == 'sample':
        cleaned_samples = pd.read_csv(file_name, sep='\t')
        sex_counts = getCounts(cleaned_samples, 'sex').reset_index()
        glucose_by_sex_plot = buildBoxPlot(cleaned_samples[cleaned_samples['glucose_value_mg/dl'] < 1000],
                                           'glucose_value_mg/dl', 'sex').update_layout(
            title='Patients Glucose Levels (Ignoring Impossible Values)')
        writeHTMLTemplate('samples by sex',sex_counts,glucose_by_sex_plot,html_name)
    elif kind == 'mutation_counts':
        gene_mutation_counts = pd.read_csv(file_name, sep='\t')
        mutation_sex_counts = getCounts(gene_mutation_counts, 'sex').reset_index()
        genes = ['EGFR', 'KEAP1', 'KRAS', 'STK11', 'TP53']
        total_gene_counts_by_sex = calculateTotals(gene_mutation_counts, genes, 'sex').reset_index()
        total_gene_counts_by_sex.columns = ['sex', 'gene', 'total_mutations']
        mutation_sex_bar_chart = buildBarPlot(total_gene_counts_by_sex, x='gene', y='total_mutations', color='sex')
        writeHTMLTemplate('mutations by sex', mutation_sex_counts, mutation_sex_bar_chart,html_name)
    else:
        print('Not a current kind of report')
        return


def writeHTMLTemplate(type,table_fig,plot_fig,filename=None):
    if type == 'samples by sex':
        if filename is None:
            filename = 'sample_glucose_levels_by_sex.html'
        table_header = 'Num of Patients By Sex'
    if type == 'mutations by sex':
        if filename is None:
            filename = 'gene_mutations_by_sex.html'
        table_header = 'Num of Patients By Sex'
    # 2. Export the Plotly figure as an HTML div (without <html>/<body> wrappers)
    # Use include_plotlyjs="cdn" for a small file, or True if the file must work offline
    chart_html = plot_fig.to_html(full_html=False, include_plotlyjs="cdn")

    # 3. Export the Pandas DataFrame as an HTML table
    table_html = table_fig.to_html(index=False, classes="data-table", border=0)

    # 4. Combine both snippets into a complete HTML page
    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Side-by-Side Report</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            margin: 30px auto;
            max-width: 1200px;
            padding: 0 20px;
            color: #333;
        }}
        .dashboard-row {{
            display: flex;
            gap: 30px;
            align-items: flex-start;
            flex-wrap: wrap; /* Stacks cleanly on mobile/narrow windows */
        }}
        .chart-col {{
            flex: 1.5; /* Gives the chart 60% of the width */
            min-width: 400px;
        }}
        .table-col {{
            flex: 1; /* Gives the table 40% of the width */
            min-width: 300px;
            overflow-x: auto; /* Adds horizontal scroll if the table has many columns */
        }}
        .data-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
            margin-top: 15px;
        }}
        .data-table th {{
            background-color: #2c3e50;
            color: #ffffff;
            text-align: left;
            padding: 12px;
        }}
        .data-table td {{
            padding: 10px 12px;
            border-bottom: 1px solid #e0e0e0;
        }}
        .data-table tr:hover {{
            background-color: #f5f7fa;
        }}
    </style>
    </head>
    <body>
        <div class="dashboard-row">
            <div class="chart-col">
                {chart_html}
            </div>
            <div class="table-col">
                <h3>{table_header}</h3>
                {table_html}
            </div>
        </div>
    </body>
    </html>
    """
    # 5. Save to file
    with open(filename, "w", encoding="utf-8") as file:
        file.write(html_template)

p = argparse.ArgumentParser()
p.add_argument("--input", required=True)
p.add_argument("--output", required=True)


a = p.parse_args()
if 'mutation' in a.input:
    createReport(a.input,'mutation_counts',a.output)
elif 'sample' in a.input:
    createReport(a.input, 'sample',a.output)
