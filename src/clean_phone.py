def clean_phone(df):
    df["Phone"].astype(str).str.replace(r"\D", "", regex=True)
    return df