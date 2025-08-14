# This file handles all database interactions for the WTP module.
import os
import pyodbc
import pandas as pd

# Function to map user-friendly names to actual database table names
def get_wtp_table_name(pw_unit, sub_system):
    if pw_unit == 'PW 3':
        if sub_system == 'Looping': return 'LoopingA'
        if sub_system == 'PWG': return 'PWG_A'
    elif pw_unit == 'PW 4':
        if sub_system == 'Looping': return 'LoopingB'
        if sub_system == 'PWG': return 'PWG_B'
    elif pw_unit == 'PW 5':
        if sub_system == 'Looping': return 'LoopingC'
        if sub_system == 'PWG': return 'PWG_C'
    # Add other mappings for PW1, PW2, PW7 here later
    return None

def fetch_wtp_data(pw_unit, sub_system, start_date, end_date):
    """
    Connects to the WTP database and fetches data for a given period.
    """
    table_name = get_wtp_table_name(pw_unit, sub_system)
    if not table_name:
        return pd.DataFrame() # Return empty dataframe if no valid table found

    # Get connection details from .env file
    server = os.getenv('WTP_DB_SERVER')
    database = os.getenv('WTP_DB_NAME')
    username = os.getenv('WTP_DB_USER')
    password = os.getenv('WTP_DB_PASSWORD')

    conn_str = (
        f'DRIVER={{ODBC Driver 17 for SQL Server}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'UID={username};'
        f'PWD={password};'
        f'TrustServerCertificate=yes;'
    )
    
    query = f"""
    SELECT *
    FROM {table_name}
    WHERE DateTime >= ? AND DateTime <= ?
    ORDER BY DateTime ASC;
    """
    
    try:
        cnxn = pyodbc.connect(conn_str)
        # Using params is safer (prevents SQL injection)
        df = pd.read_sql(query, cnxn, params=[start_date, end_date])
        cnxn.close()
        return df
    except Exception as e:
        print(f"Error fetching WTP data: {e}")
        return pd.DataFrame() # Return empty dataframe on error
    
def analyze_wtp_data(df):
    """
    Performs summary analysis on the WTP data.
    """
    if df.empty:
        return None
    
    # We only want to analyze numeric columns, exclude the DateTime
    numeric_cols = df.select_dtypes(include='number').columns
    
    # Calculate statistics using pandas' describe() method
    # This is very efficient!
    analysis = df[numeric_cols].describe().loc[['mean', 'min', 'max', 'std']]
    
    # Round the results for cleaner presentation
    return analysis.round(2)


def create_wtp_graph(df):
    """
    Creates an interactive graph using Plotly.
    """
    if df.empty:
        return None
    
    import plotly.graph_objects as go
    from plotly.io import to_html

    # Create a new Plotly figure
    fig = go.Figure()

    # Let's pick a few important columns to plot for this example
    # In the future, this list could be dynamic
    cols_to_plot = ['PT09C', 'PT10C', 'TOC_LoopC', 'Loop_LevelC'] # Example for PW5 Looping

    # Add a line (trace) to the graph for each column
    for col in cols_to_plot:
        if col in df.columns:
            fig.add_trace(go.Scatter(x=df['DateTime'], y=df[col],
                                    mode='lines',
                                    name=col))

    # Update the layout to look professional
    fig.update_layout(
        title='Process Trend Analysis',
        xaxis_title='Date and Time',
        yaxis_title='Value',
        legend_title='Parameters',
        template='plotly_white' # A clean template
    )

    # Convert the figure to HTML that we can embed in our web page
    graph_html = to_html(fig, full_html=False, include_plotlyjs='cdn')
    
    return graph_html