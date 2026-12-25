# OSINT & Local App Debugging Notes (3-Hour Troubleshooting Log)

## 1. Live Location Tracker (Node.js / Express / Socket.IO)
- **Issue:** Browser error `Failed to lookup view "login" in views directory "C:\Users\zxvah\views"`.
- **Cause:** Server was started from `C:\Users\zxvah` instead of the project root, so Express looked for `views` in the wrong folder.
- **Fix:** Always start from the project root:
  ```cmd
  cd C:\Users\zxvah\live-location-tracker
  npm start