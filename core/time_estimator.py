import datetime

def predict_eta(departure_str: str, distance_km: float, speed: float = 60.0) -> datetime.datetime:
    dep_time = datetime.datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    hours_needed = distance_km / speed
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    return eta