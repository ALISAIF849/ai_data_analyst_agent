from app import config
from tools.data_loader import load_dataset
from tools.data_cleaner import clean_data
from agents.analysis_agent import run_analysis_agent
from agents.visualization_agent import run_visualization_agent
from agents.insight_agent import generate_business_insights
from agents.validator import validate_results
from memory.logger import log_step

def run_agent(file_path):
    log_step("Agent started")

    df = clean_data(load_dataset(file_path))

    results = {}
    results["analysis"] = run_analysis_agent(df)
    results["charts"] = run_visualization_agent(df)["charts"]
    results["insights"] = generate_business_insights(results["analysis"])

    if not validate_results(results):
        raise Exception("Validation failed")

    log_step("Agent completed")
    return results
