import time
import pyperclip
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, available_timezones
import zoneinfo

import json

def get_time():
    return int(time.time())

def format_d(time):
    default = f"t:{time}"
    return default

def discord_time(style, unix = None):
    if unix == None:
        unix = get_time()

    d = format_d(unix)
    return (f"<{d}:{style_dict[style]}>")

def load_timezones():
    with open("TimeZone_data.json", "r") as f:
        timezones = json.load(f)
    return timezones


style_dict = {
    "default": "d",
    "short time": "t",
    "long time": "T",
    "short date": "d",
    "long date": "D",
    "semi full": "f",
    "full": "F",
    "relative": "R"
}

def get_unix_time(time_str, timezone):
    # Parse the time string into a datetime object
    dt = datetime.strptime(time_str, "%I.%M %p %d %b %Y")
    
    # Set the timezone
    tz = ZoneInfo(timezone)
    
    # Convert the datetime object to the specified timezone
    dt = dt.astimezone(tz)
    
    unix_time = int(dt.timestamp())
    
    return unix_time

timezones = load_timezones()

time_str = "10.00 pm 08 May 2026"
zone_str = "Asia/Dhaka"
pyperclip.copy(discord_time("relative", get_unix_time(time_str,zone_str)))

