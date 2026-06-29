#Import libraries

import pandas as pd #Read and write CSV File
import numpy as np #Mathematical Calculation
from sklearn.linear_model import LinearRegression #ML Prediction Model

file_name="usage_data.csv"

#Load data from CSV
def load_data():
    try:
        return pd.read_csv(file_name)
    
    except FileNotFoundError:
        print("File not Found")

        #create empty dataframe if file doesn't exist
        return pd.DataFrame(columns=["Month","Usage"])

#save data to CSV
def save_data(df):
    df.to_csv(file_name,index=False)

#view all records
def view_summary():
    df=load_data()

    if len(df) == 0:
        print("No data available.")
    else:
        print("usage data")
        print(df)
    
#Add new usage record
def add_usage_data():
    try:
        month=int(input("Enter Month:"))
        usage=float(input("Enter usage:"))

        df=load_data()

        df.loc[len(df)]=[month,usage]

        save_data(df)

        print("Data added successfully")

    except ValueError:
        print("Please enter valid numbers")

#update existing record\
def update_usage_data():
    try:
        month=int(input("Enter Month to update:"))

        df=load_data()

        if month in df["Month"].values:

            new_usage=float(input("Enter new usage:"))

            df.loc[df["Month"]==month,"Usage"] = new_usage

            save_data(df)

            print("Record updated successfully!")

        else:
            print("Month not found.")

    except ValueError:
        print("Invalid Input")

#Numpy analysis
def numpy_analysis():

    df=load_data()

    if len(df) == 0:
        print("No data available.")
        return
    
    usage = np.array(df["Usage"])

    print("Numpy Analysis")
    print("Average Usage:", np.mean(usage))
    print("Maximum Usage:",np.max(usage))
    print("Minimum usage",np.min(usage))

#Machine learning Prediction
def train_and_predict():
    df=load_data()

    if len(df) < 2:
        print("Not enough data for prediction")
        return

    X=df[["Month"]]
    y=df["Usage"]

    model=LinearRegression()
    model.fit(X, y)

    future_month=int(input("Enter future month:"))

    prediction=model.predict([[future_month]])

    print(
        f"predicted usage for month{future_month}:"
        f"{prediction[0]:.2f}"
    )

#Main Menu
def main():
    while True:

        print("=========Utility usage Prediction Tool========")
        print("1. View Data")
        print("2. Add Usage Data")
        print("3. Update usage data")
        print("4. NumPy Analysis")
        print("5. Predict future Usage")
        print("6. Exit")

        choice=input("Enter choice:")

        if choice=="1":
            view_summary()

        elif choice=="2":
            add_usage_data()

        elif choice=="3":
            update_usage_data()

        elif choice=="4":
            numpy_analysis()

        elif choice=="5":
            train_and_predict()

        elif choice=="6":
            print("Thank You!")
            break
        
        else:
            print("Invalid Choice!")

#Program Starr
main()