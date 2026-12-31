FROM python:3.12-alpine
WORKDIR /app
COPY app.py .
RUN adduser -D -u 10001 appuser
USER 10001
EXPOSE 8000
CMD ["python3", "app.py"]
