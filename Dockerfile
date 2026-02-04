# 1. Use a lightweight Python version
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy requirements first (for caching speed)
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your code (including main.py)
COPY . .

# 6. Expose the port (FastAPI default)
EXPOSE 8000

# 7. Run the app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]