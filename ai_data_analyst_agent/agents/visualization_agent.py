import os
from datetime import datetime

from tools.visualizer import generate_histogram

def run_visualization_agent(df):
    session_dir = os.path.join("outputs", "charts", datetime.now().strftime("%Y%m%d_%H%M%S"))
    charts = []
    for col in df.select_dtypes(include="number").columns:
        charts.append(generate_histogram(df, col, output_dir=session_dir))
    return {"charts": charts}
