# Use python:3.12-slim as the base image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements.txt file into the container
COPY requirements.txt .

<<<<<<< HEAD
# Install the dependencies
RUN pip install --no-cache-dir .
=======
# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt
>>>>>>> 23f7596 (Introduce automated testing and Jenkins CI CD)

# Copy the app.py file into the container
COPY app.py .

# Copy the grades.py file into the container
COPY grades.py .

# Expose TCP port 5000
EXPOSE 5000

# Start the application using python app.py
CMD ["python", "app.py"]
