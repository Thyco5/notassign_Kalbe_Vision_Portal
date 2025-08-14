# This file defines the URLs (routes) for the WTP section of our site.
from flask import render_template, request
from . import wtp_bp
from .utils import fetch_wtp_data
from .utils import fetch_wtp_data, analyze_wtp_data, create_wtp_graph

# The main page for the WTP section, showing the PW unit selector.
@wtp_bp.route('/')
def wtp_index():
    # In the future, we can pass a list of PW units from a config file.
    pw_units = ['PW 3', 'PW 4', 'PW 5'] # Let's start with the ones we've mapped
    return render_template('wtp_selector.html', pw_units=pw_units)

# This route handles the form submission and displays the final report.
@wtp_bp.route('/report', methods=['GET', 'POST'])
def wtp_report():
    if request.method == 'POST':
        # Get the user's choices from the form
        pw_unit = request.form.get('pw_unit')
        sub_system = request.form.get('sub_system')
        start_date = request.form.get('start_date')
        end_date = request.form.get('end_date')

        # --- Step 1: Fetch the raw data (same as before) ---
        data_df = fetch_wtp_data(pw_unit, sub_system, start_date, end_date)

        # --- Step 2: NEW - Perform analysis ---
        analysis_df = analyze_wtp_data(data_df)

        # --- Step 3: NEW - Create the interactive graph ---
        graph_html = create_wtp_graph(data_df)

        # --- Step 4: Pass ALL the data to the template ---
        return render_template('wtp_report.html',
                               # We pass the analysis results as HTML
                               analysis_table=analysis_df.to_html(classes='table table-striped') if analysis_df is not None else None,
                               # We pass the graph HTML
                               graph_html=graph_html,
                               # We still pass the raw data for the full table
                               data_table=data_df.to_html(classes='table table-striped', index=False),
                               pw_unit=pw_unit,
                               sub_system=sub_system)

    # If it's a GET request, just show an empty page or redirect.
    return "Please select a report from the WTP selector."