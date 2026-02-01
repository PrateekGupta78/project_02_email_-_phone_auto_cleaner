def remove_invalid(df):
    df = df.dropna(subset=["Email", "Phone"])
    return df