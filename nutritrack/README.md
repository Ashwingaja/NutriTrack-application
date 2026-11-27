# NutriTrack
Build: `docker build -t nutritrack:1.0 .`
Run: `docker run -d --name nutritrack -p 8080:8080 -v nutritrack-data:/app/data nutritrack:1.0`
Open http://localhost:8080. Single-user demo; no authentication. Nutrition estimates are illustrative, not verified dietary data. Reminders appear in the open page only. For OpenShift use a writable PVC at /app/data.
