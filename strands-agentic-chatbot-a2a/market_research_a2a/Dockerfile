# Use the official Python image from Docker Hub
FROM python:3.13-slim

# Set the working directory
WORKDIR /app

# Install curl for healthchecks
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Create the gateway user and group
RUN addgroup --system agent && adduser --system --ingroup agent agent

# Copy the rest of the application code
COPY agent.py /app/

# Set the correct ownership after copying the files
RUN chown -R agent:agent /app

# Switch to the non-root user
USER agent

# Expose the port that the app runs on
EXPOSE 9000

# Command to run the agent
CMD ["python3", "agent.py"]
