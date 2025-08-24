import pandas as pd

class AnimeDataLoader:
    def __init__(self,original_csv : str,updated_csv:str):
        self.original_csv = original_csv
        self.updated_csv = updated_csv

    def load_and_process(self):
        df=pd.read_csv(self.original_csv,encoding='utf-8',on_bad_lines='skip').dropna()
        required_cols={"Name","Genres","sypnopsis"}

        missing= required_cols - set(df.columns)

        if missing:
            raise ValueError(f"Missing column in CSV file")
        
        df["combined_info"]=(
            "Title : " + df["Name"] + "..Overview : " + df["sypnopsis"] + "Genres : " + df["Genres"]
        )

        df[['combined_info']].to_csv(self.updated_csv,index=False,encoding='utf-8')

        return self.updated_csv
        
