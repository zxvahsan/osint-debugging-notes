OSINT & Local App Debugging Notes
A collection of debugging notes and a Python Tkinter utility for phone-number prefix lookup.

Contents
`Fixes.md` — Troubleshooting log covering Node.js/Express (`views` path), PhoneInfoga API keys, GhostTrack/Sherlock issues, and Tkinter/Nominatim fixes.
`main.py` — Tkinter GUI that shows approximate country, carrier/ISP, timezone, local phone time, and country-level coordinates from a phone number's prefix.
`requirements.txt` — Python dependencies.

What this tool does and does NOT do
✅ Uses `phonenumbers` to infer country, carrier, and timezone from the number prefix.
✅ Uses OpenStreetMap/Nominatim with a fallback country centroid for approximate coordinates.
❌ Does not track live GPS location.
❌ Cannot access private accounts or social profiles without consent.
Any valid number from a country (e.g. India +91) returns the same country-level centroid — not the user's live position.

Run
```bash
pip install -r requirements.txt
python main.py

Enter a number with country code (example: +919876543210), then click LOOK UP.


Disclaimer
For educational and authorized use only. Only test numbers you own or have explicit permission to investigate.

3. Click **Commit changes** (green button).

### Optional: final check
After saving, click on `main.py` and `requirements.txt` in the file list to verify they show your clean code. Your public link will be:
`https://github.com/zxvahsan/osint-debugging-notes`
