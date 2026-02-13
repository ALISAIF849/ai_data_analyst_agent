def basic_analysis(df):
    return {
        "rows": df.shape[0],
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "statistics": df.describe(include="all").to_dict()
    }
