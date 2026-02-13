from agents.llm_client import ask_llm

def generate_business_insights(analysis):
    prompt = f"""
    Given this data analysis:
    {analysis}

    Write 5 business-level insights in simple language.
    """
    return ask_llm(prompt)
