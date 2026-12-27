# Secure the task image simulation

Step through [the offline animation](../slides.html) with the arrow keys. Predict the outcome before the final step.

**Detect** · `Blocked synthetic secret`

A Trivy rule detects a deliberately fake marker in the practice settings. The scanner must reject that image first.

**Repair** · `COPY settings.txt /app/settings.txt`

Build a second image from the original clean base. The replacement file contains only an instruction to load the value at runtime.

**Inventory** · `CycloneDX library count`

Scan the repaired archive again and check that the inventory includes FastAPI and the PostgreSQL driver psycopg.
