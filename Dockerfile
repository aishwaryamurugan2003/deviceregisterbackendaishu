FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt /app/

RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY . /app/

EXPOSE 8000

ENTRYPOINT "uvicorn" "main:app" "--host" "0.0.0.0" "--port" "8000"
