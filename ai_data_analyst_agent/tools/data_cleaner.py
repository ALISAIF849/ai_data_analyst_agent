def clean_data(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    df = df.drop_duplicates()
    df = df.ffill().bfill()
    return df
