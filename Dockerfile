FROM python:3.11-slim

WORKDIR /app

# Copy files
COPY app/ app/
COPY model/ model/
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]