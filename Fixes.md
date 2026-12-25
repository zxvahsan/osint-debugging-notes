# OSINT & Local App Debugging Notes (3-Hour Troubleshooting Log)

## 1. Live Location Tracker (Node.js / Express / Socket.IO)
- **Issue:** Browser error `Failed to lookup view "login" in views directory "<project-folder>\views"`.
- **Cause:** Server was started from `<project-folder>` instead of the project root, so Express looked for `views` in the wrong folder.
- **Fix:** Always start from the project root:
  ```cmd
  cd <project-folder>\live-location-tracker
  npm start

  ```

## 2. PhoneInfoga & numdb-lookup (Phone OSINT)
- **Issue:** Numverify scanner returned `API key is not defined` / `You cannot consume this service`.
- **Cause:** `.env` file was named `Numverify.env` instead of `.env`; APILayer free tier often restricts HTTPS usage.
- **Fix:** Rename to `.env` with `NUMVERIFY_API_KEY=your_key` (no quotes), restart server.
- **Limitations learned:**
  - ENUM/DNS lookup returns no records for normal mobile (+91) SIM numbers (only VoIP/SIP).
  - Spam/recovery probes fail with HTTP 404/410/509 due to outdated endpoints and bot protection.
  - Phone tools only provide country, carrier/ISP, timezone, and Google Dork links—not live GPS or private social profiles.

## 3. GhostTrack / Sherlock (Username OSINT)
- **Issue:** `NameResolutionError: Failed to resolve 'www.ello.co'`.
- **Cause:** Ello shut down in 2023; dead domains crash the script.
- **Fix:** Comment out/remove `ello.co`, `stumbleupon.com`, `periscope.tv`; always include `python` when running (`python GhostTR.py`).
- **Indentation fixes:** Multi-line `PhotoImage(` blocks must be commented on every line (`#`), not just the first line.
- **False positives:** Sherlock/FootprintIQ flagged usernames (e.g., Houzz) that returned 404—sites returning 200 OK for missing users cause false positives. Verify every link manually.

## 4. Python Tkinter Phone Tracker (Trace-mobile-number-location)
- **Issues fixed:**
  - `ModuleNotFoundError: timezonefinder` -> `pip install phonenumbers geopy pytz timezonefinder pillow`.
  - Hardcoded image paths (`M:/MOK/...`) removed; replaced with text button (`TRACK`).
  - `timezone_at()` fixed to pass both `lat` and `lng`.
  - Nominatim 1-second timeout fixed with `timeout=10` and country centroid fallback.
- **Important reality check:**
  - Pin `22.3511148, 78.6677428` is the geographic center of India (returned by OpenStreetMap for "India"), not the person's live location.
  - Any +91 number returns the same centroid.

## 5. Safe Practices
- No public tool can track live GPS from a phone number alone without consent or carrier/legal access.
- Real location options: Google Find My Device / Apple Find My, WhatsApp Live Location, or consent link (`/weather`) with browser permission.
