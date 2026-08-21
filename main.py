from google.transit import gtfs_realtime_pb2
from datetime import datetime
from zoneinfo import ZoneInfo
import requests


feed = gtfs_realtime_pb2.FeedMessage()
response = requests.get('https://passio3.com/ncstateuni/passioTransit/gtfs/realtime', allow_redirects=True)
feed.ParseFromString(response.content)
dt_est = datetime.fromtimestamp(feed.header.timestamp, ZoneInfo("America/New_York"))

vehicle_count = 0
alert_count = 0
trip_count = 0

for entity in feed.entity:
    if entity.HasField("vehicle"):
        vehicle_count += 1
    elif entity.HasField("trip_update"):
        trip_count += 1
    elif entity.HasField("alert"):
        alert_count += 1

print(f"feed timestamp: {dt_est}")
print(f"entities: {vehicle_count + alert_count + trip_count} total → {vehicle_count} vehicle, {trip_count} trip_update, {alert_count} alert")


