FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir python-telegram-bot==20.3 py-trello==0.24.0 python-dotenv==1.0.0

CMD ["python", "checkbotwork.py"]