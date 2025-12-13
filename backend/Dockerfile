FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN apt-get update && apt-get install -y \
	ca-certificates \
	wget \
	libnss3 \
	libatk-bridge2.0-0 \
	libgtk-3-0 \
	libx11-xcb1 \
	libxcomposite1 \
	libxdamage1 \
	libxrandr2 \
	libasound2 \
	libpangocairo-1.0-0 \
	libgbm1 \
	fonts-liberation \
	libu2f-udev \
	libxss1 \
	libxcb1 \
	&& rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir -r requirements.txt
RUN python -m playwright install --with-deps || true
COPY ./app ./app
EXPOSE 8000
COPY ./alembic.ini ./
COPY ./alembic ./alembic
COPY wait-for-db.sh ./wait-for-db.sh
RUN chmod +x ./wait-for-db.sh
CMD ["/bin/sh", "-c", "./wait-for-db.sh"]
