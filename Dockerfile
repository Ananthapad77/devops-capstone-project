FROM python:3.9-slim

# Set up the working directory and install requirements
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --upgrade pip wheel && \
    pip install --no-cache-dir -r requirements.txt

# Copy the service code
COPY service/ ./service/

# Do not run as root
RUN useradd --uid 1000 theia && chown -R theia /app
USER theia

# Run the service with gunicorn
EXPOSE 8080
CMD ["gunicorn", "--bind=0.0.0.0:8080", "--log-level=info", "service:app"]
