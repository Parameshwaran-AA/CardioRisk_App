FROM python:3.10-slim

WORKDIR /app

# Install system dependencies (needed for LightGBM/XGBoost on some linux distros)
RUN apt-get update && apt-get install -y libgomp1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]