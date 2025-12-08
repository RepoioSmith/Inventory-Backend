FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

# Apuntamos a run.py en lugar de app.py
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "run:app"]