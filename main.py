from src.read_file import read_excel
from src.clean_email import clean_email
from src.clean_phone import clean_phone
from src.remove_invalid import remove_invalid
from src.remove_duplicates import remove_duplicates
from src.save_file import save_excel

def main():
    df = read_excel("data/raw_customers.xlsx")
    df = clean_email(df)
    df = clean_phone(df)
    df = remove_invalid(df)
    df = remove_duplicates(df)
    save_excel(df, "data/clean_customers.xlsx")

if __name__ == "__main__":
    main()