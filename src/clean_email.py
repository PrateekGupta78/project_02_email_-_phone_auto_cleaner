def clean_email(df):
    df["Email"] = df["Email"].str.lower()
    return df