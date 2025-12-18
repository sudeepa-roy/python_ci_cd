FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "module/number_to_word.py", "5"]


# docker build -t number-to-word .
# docker run number-to-word
