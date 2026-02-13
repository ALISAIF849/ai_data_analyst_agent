import os
import pandas as pd

from tools.analyzer import basic_analysis
from tools.data_cleaner import clean_data
from tools.visualizer import generate_histogram

def test_basic_analysis_keys():
    df = pd.DataFrame({"a": [1, 2, None], "b": ["x", "y", "z"]})
    result = basic_analysis(df)
    assert "rows" in result
    assert "columns" in result
    assert "missing_values" in result
    assert "statistics" in result

def test_clean_data_dedup_and_fill():
    df = pd.DataFrame({"a": [1, 1, None], "b": ["x", "x", "y"]})
    cleaned = clean_data(df)
    assert cleaned.shape[0] == 2
    assert cleaned["a"].isnull().sum() == 0

def test_generate_histogram_writes_file(tmp_path):
    df = pd.DataFrame({"a": [1, 2, 3]})
    output_dir = tmp_path / "charts"
    path = generate_histogram(df, "a", output_dir=str(output_dir))
    assert os.path.exists(path)
