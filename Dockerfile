# Stage 1: Base build stage
FROM python:3.13-slim AS builder

#Create the app directory
RUN mkdir /app

# Set the working directory
WORKDIR /app

# Set environment variables to optimize Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies first for caching benefit
RUN pip install --upgrade pip
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Production stage
FROM python:3.13-slim

# Create a non-privileged user that the app will run under.
# See https://docs.docker.com/go/dockerfile-user-best-practices/
ARG UID=10001
#RUN adduser \
#  --disabled-password \
#  --gecos "" \
#  --home "/nonexistent" \
#  --shell "/sbin/nologin" \
#  --no-create-home \
#  --uid "${UID}" \
#  appuser

# Followed this youtube for setting up production https://www.youtube.com/watch?v=1v3lqIITRJA&t=7s
#Docker + Django: Containerize the Right Way with Nginx, Postgresql & Gunicorn
RUN useradd -m -r appuser && \
  mkdir /app && \
  chown -R appuser /app


# Copy the Python dependencies from the builder stage
COPY --from=builder /usr/local/lib/python3.13/site-packages/ /usr/local/lib/python3.13/site-packages/
COPY --from=builder /usr/local/bin/ /usr/local/bin/

# Set the working directory
WORKDIR /app

# Copy the source code into the container.
COPY --chown=appuser . .

# Set environment variables to optimize Python
# Prevents Python from writing pyc files.
ENV PYTHONDONTWRITEBYTECODE=1
# Keeps Python from buffering stdout and stderr to avoid situations where
# the application crashes without emitting any logs due to buffering.
ENV PYTHONUNBUFFERED=1

# Switch to the non-privileged user to run the application.
USER appuser

# Expose the port that the application listens on.
EXPOSE 8000

# Make entry file executable
RUN chmod +x /app/entrypoint.prod.sh


# Start the application using Gunicorn
#CMD ["/app/entrypoint.prod.sh"]

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "k8qik_proj.wsgi:application"]
