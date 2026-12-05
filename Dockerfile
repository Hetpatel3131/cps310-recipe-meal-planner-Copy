
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py recipe_utils.py recipes.json config.json ./

CMD ["python", "app.py"]
