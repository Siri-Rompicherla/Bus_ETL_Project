import pandas as pd

def extract_data():
    routes = pd.read_csv("data/raw/bus_routes.csv")
    stops = pd.read_csv("data/raw/bus_stops.csv")
    schedule = pd.read_csv("data/raw/bus_schedule.csv")

    print(routes.head())
    print(stops.head())
    print(schedule.head())

    return routes, stops, schedule