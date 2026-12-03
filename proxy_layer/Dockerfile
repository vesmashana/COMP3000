FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m appuser
USER appuser

EXPOSE 9000

CMD ["gunicorn", "--workers", "1", "--threads", "4", "--bind", "0.0.0.0:9000", "app:app"]