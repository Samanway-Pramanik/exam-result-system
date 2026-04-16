import pandas as pd

# Now processing both academic and payment data
def process_data(df):

    # Academic Part

    # filling missing marks with 0
    df[["math", "physics", "chemistry"]] = df[["math", "physics", "chemistry"]].fillna(0)
    
    # calculating total marks
    df["total"] = df["math"] + df["physics"] + df["chemistry"]
    
    # calculating percentage
    df["percentage"] = df["total"] / 3

    # now assigning grade
    def give_grade(p):
        if p >= 90:
            return "A"
        elif p >= 75:
            return "B"
        elif p >= 50:
            return "C"
        else:
            return "F"

    df["grade"] = df["percentage"].apply(give_grade)

    # calculating rank (higher total = better rank)
    df["rank"] = df["total"].rank(ascending=False)




    # Payment part
    
    # converting to datetime
    df["payment_date"] = pd.to_datetime(df["payment_date"], errors='coerce')
    df["payment_due_date"] = pd.to_datetime(df["payment_due_date"], errors='coerce')

    # now calculating days late
    df["days_late"] = (df["payment_date"] - df["payment_due_date"]).dt.days

    # handling negative and null values
    df["days_late"] = df["days_late"].fillna(0)
    df["days_late"] = df["days_late"].apply(lambda x: x if x > 0 else 0)

    # calculating penallty amount
    df["penalty_amount"] = df["days_late"] * df["penalty_per_day"]

    # now deciding payment  status
    def check_status(row):
        if pd.isna(row["payment_date"]):
            return "Pending"
        elif row["days_late"] > 0:
            return "Late"
        else:
            return "Paid"

    df["payment_status"] = df.apply(check_status, axis=1)

    return df