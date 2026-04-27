FROM python:3.10-alpine

WORKDIR /app

RUN addgroup -S app && adduser -S app -G app

COPY . .

RUN chown -R app:app /app

USER app

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://127.0.0.1:8080 || exit 1

CMD ["python", "app.py"]
