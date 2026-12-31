FROM python:latest
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENV API_KEY=cle-factice-du-tp
EXPOSE 8000
CMD uvicorn app.main:app --host 127.0.0.1 --port 8000
