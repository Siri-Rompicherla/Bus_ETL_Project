import pandas as pd

def check_data(df, name):

    print()

    print("="*40)

    print(name)

    print("="*40)

    print()

    print(df.info())

    print()

    print(df.isnull().sum())

    print()

    print("Duplicate Rows :", df.duplicated().sum())

def validate_schedule(schedule):

    print()

    print("Checking Arrival Time...")

    print(schedule["ArrivalTime"].isnull().sum())

    print()

    print("Checking Departure Time...")

    print(schedule["DepartureTime"].isnull().sum())

    print()

    print("Checking Stop Sequence...")

    print(schedule["StopSequence"].min())

def merge_tables(routes, stops, schedule):

    df = schedule.merge(routes, on=["RouteID", "BusNumber", "City"])

    df = df.merge(stops,
                  on=["StopID", "City", "StopName"],
                  suffixes=("", "_stop"))

    return df


def peak(hour):

    if 6 <= hour <= 9:
        return "Morning Peak"

    elif 16 <= hour <= 19:
        return "Evening Peak"

    else:
        return "Off Peak"


    df["PeakHour"] = df["ArrivalTime"].dt.hour.apply(peak)


def add_features(df):

    df["ArrivalTime"] = pd.to_datetime(df["ArrivalTime"])

    df["DepartureTime"] = pd.to_datetime(df["DepartureTime"])

    df["StopDuration"] = (
        df["DepartureTime"] - df["ArrivalTime"]
    ).dt.total_seconds() / 60

    df["PeakHour"] = df["ArrivalTime"].dt.hour.apply(peak)

    df["ServiceDate"] = pd.to_datetime(df["ServiceDate"])

    df["Day"] = df["ServiceDate"].dt.day_name()

    df["Weekend"] = df["Day"].isin(["Saturday", "Sunday"])

    return df

def save_data(df):

    df.to_csv("data/final_schedule.csv", index=False)

    print("final_schedule.csv created successfully!")
