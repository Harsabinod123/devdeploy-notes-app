FROM python:3.12-slim
WORKDIR /app
RUN apt-get update 
COPY requirements.txt /app
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python","app.py"]
