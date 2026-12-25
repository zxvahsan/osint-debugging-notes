"""
Phone Number Info Lookup (Tkinter GUI)
--------------------------------------
Educational OSINT tool that shows approximate country, carrier/ISP,
timezone, local phone time, and country-level coordinates from a
phone number's prefix.

IMPORTANT:
- This does NOT track live GPS location.
- Coordinates are approximate country/region centroids from OpenStreetMap.
- Only use on numbers you own or have permission to check.

Requirements:
    pip install phonenumbers geopy pytz timezonefinder pillow
"""

from tkinter import *
import phonenumbers
import pytz
from phonenumbers import carrier, geocoder, timezone
from geopy.geocoders import Nominatim
from datetime import datetime

# Approximate country centroids used only as fallback if geocoding times out
FALLBACK_COORDS = {
    "India": (20.5937, 78.9629),
    "United States": (39.8283, -98.5795),
    "United Kingdom": (55.3781, -3.4360),
}


def Track_func():
    entry_number = entry_var.get().strip()

    if not entry_number:
        country.config(text="Country: Enter a number first")
        return

    try:
        # Parse with default region IN as fallback if +country code is missing
        try:
            number = phonenumbers.parse(entry_number)
        except phonenumbers.NumberParseException:
            number = phonenumbers.parse(entry_number, "IN")

        if not phonenumbers.is_valid_number(number):
            country.config(text="Country: Invalid number (include country code, e.g. +91...)")
            return

        # Country / Region
        locate_country = geocoder.description_for_number(number, "en") or "Unknown"
        country.config(text=f"Country: {locate_country}")

        # Carrier / SIM
        operator = carrier.name_for_number(number, "en") or "Unknown"
        sim.config(text=f"SIM: {operator}")

        # Timezone
        tz_list = timezone.time_zones_for_number(number)
        tz_name = tz_list[0] if tz_list else None
        zone.config(text=f"TimeZone: {tz_name or 'Unknown'}")

        # Phone local time from timezone (works even if geocoding is slow)
        if tz_name:
            home = pytz.timezone(tz_name)
            local_time = datetime.now(home)
            clock.config(text=f"Phone Time: {local_time.strftime('%I:%M %p')}")
        else:
            clock.config(text="Phone Time: Unknown")

        # Approximate coordinates (country/region centroid, NOT live GPS)
        lat, lng = None, None
        try:
            geolocator = Nominatim(user_agent="phone_number_lookup_demo", timeout=10)
            location = geolocator.geocode(locate_country)
            if location:
                lat, lng = location.latitude, location.longitude
        except Exception as e:
            print("Geocode warning:", e)

        if lat is None or lng is None:
            lat, lng = FALLBACK_COORDS.get(locate_country, (None, None))

        if lat is not None and lng is not None:
            latitude.config(text=f"Latitude: {lat}")
            logitude.config(text=f"Longitude: {lng}")
        else:
            latitude.config(text="Latitude: Unknown")
            logitude.config(text="Longitude: Unknown")

    except Exception as e:
        print("Error:", e)


# Main window
main_window = Tk()
main_window.title("Phone Number Info Lookup")
main_window.geometry("805x785")
main_window.resizable(False, False)

# Header
Label(main_window, text="ENTER NUMBER TO LOOK UP",
      font="Roboto 24 bold").pack(pady=20)

# Input box
entry_var = StringVar()
entry_number = Entry(main_window, textvariable=entry_var,
                     width=22, justify="center",
                     font="Lato 20", background="white",
                     relief="solid", borderwidth=2)
entry_number.place(x=210, y=110)

# Button
Button(main_window, text="LOOK UP", font="Lato 14 bold",
       command=Track_func).place(x=350, y=180)

# Result labels
country = Label(main_window, text="Country: ", fg="black", font="Lato 10 bold")
country.place(x=150, y=350)

sim = Label(main_window, text="SIM: ", fg="black", font="Lato 10 bold")
sim.place(x=450, y=350)

zone = Label(main_window, text="TimeZone: ", fg="black", font="Lato 10 bold")
zone.place(x=150, y=450)

clock = Label(main_window, text="Phone Time: ", fg="black", font="Lato 10 bold")
clock.place(x=450, y=450)

latitude = Label(main_window, text="Latitude: ", fg="black", font="Lato 10 bold")
latitude.place(x=150, y=550)

logitude = Label(main_window, text="Longitude: ", fg="black", font="Lato 10 bold")
logitude.place(x=450, y=550)

# Footer note
Label(main_window, text="Note: Approximate country/carrier/timezone info only — NOT live GPS.",
      fg="gray", font="Lato 9 italic").place(x=180, y=720)

main_window.mainloop()