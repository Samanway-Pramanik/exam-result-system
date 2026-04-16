import pandas as pd

#reading CSV file
def load_data():
    df = pd.read_csv("data/students.csv")
    return df