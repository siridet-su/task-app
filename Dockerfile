FROM python:3.10-slim
WORKDIR /app

# ติดตั้ง dependencies สำหรับ PostgreSQL
RUN apt-get update && apt-get install -y libpq-dev gcc

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ก๊อปปี้โค้ดทั้งหมด
COPY . .

# รัน Backend เซิร์ฟเวอร์
CMD ["python", "backend/app.py"]