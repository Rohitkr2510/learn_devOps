FROM python:3.12-alpine
WORKDIR /app
COPY app.py .
RUN adduser -D appuser
USER appuser
EXPOSE 8000
CMD ["python3", "app.py"]
