# Docker file 
FROM python:3.12-slim

# set working directory 
WORKDIR /app

# copy project files
COPY . /app

# Install dependencies 
RUN pip install -r requirements.txt 

# expose django port 
EXPOSE 8000

# Run the server 

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]