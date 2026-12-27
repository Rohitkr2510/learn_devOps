# Secure the task image

Development, security and operations (DevSecOps) brings security checks into everyday development. An image is the package used to start a container. A software bill of materials (SBOM) lists the components inside that package.

**Detect** · `Blocked synthetic secret`

A Trivy rule detects a deliberately fake marker in the practice settings. The scanner must reject that image first.

**Repair** · `COPY settings.txt /app/settings.txt`

Build a second image from the original clean base. The replacement file contains only an instruction to load the value at runtime.

**Inventory** · `CycloneDX library count`

Scan the repaired archive again and check that the inventory includes FastAPI and the PostgreSQL driver psycopg.

## Interview questions

Why include a known fake marker?

Can a clean secret scan prove that every dependency is safe?
