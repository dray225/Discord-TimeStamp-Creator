import tkinter as tk
from datetime import datetime
from zoneinfo import ZoneInfo

def get_unix_time(time_str, timezone):
    # Parse the time string into a datetime object
    dt = datetime.strptime(time_str, "%h.%M %p %d %b %Y")
    
    # Set the timezone
    tz = ZoneInfo(timezone)
    
    # Convert the datetime object to the specified timezone
    dt = dt.astimezone(tz)
    
    unix_time = int(dt.timestamp())
    
    return unix_time

def calculate_unix_time():
    time_str = entry_time.get()
    timezone = combo_timezone.get()
    unix_time = get_unix_time(time_str, timezone)
    label_result.config(text=f"Unix time: {unix_time}")

# Create the main window
window = tk.Tk()

# Create a label widget
label_time = tk.Label(window, text="Time:")
label_time.pack()

# Create an entry field widget
entry_time = tk.Entry(window)
entry_time.pack()

# Create a label widget for the timezone dropdown
label_timezone = tk.Label(window, text="Timezone:")
label_timezone.pack()

# Create a dropdown widget for the timezone selection
combo_timezone = tk.StringVar(window)
combo_timezone.set("Australia/Sydney")  # Default timezone
combo_timezone_dropdown = tk.OptionMenu(window, combo_timezone, "Australia/Sydney", "America/New_York", "Europe/London")
combo_timezone_dropdown.pack()

# Create a button widget to calculate the Unix time
button_calculate = tk.Button(window, text="Calculate", command=calculate_unix_time)
button_calculate.pack()

# Create a label widget to display the result
label_result = tk.Label(window, text="")
label_result.pack()

# Start the main event loop
window.mainloop()