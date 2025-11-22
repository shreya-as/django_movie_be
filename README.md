# Django Movie Booking & Search Backend (django_movie_be)

## Project Description / Objective
A backend system for **movie showtimes, seat reservations, and advanced movie search**.  
The project provides:

- Seat reservation with real-time updates via WebSockets
- Payment processing and email notifications
- Multi-region database support (Asia, Europe, America)
- Full-text search, autocomplete, related movies, and trending movie features
- High-performance caching for repeated queries
- JWT-based authentication

This system ensures scalable, concurrent handling of seat reservations and movie data.

## Tools & Technologies Used
- **Frameworks:** Django 5.2, Django REST Framework, Channels  
- **Databases:** PostgreSQL (with multi-region sharding)  
- **Search / Analytics:** Elasticsearch, Django-Haystack  
- **Caching / Messaging:** Redis, Celery, AMQP  
- **Other Libraries:** Python-dotenv, PyJWT, Uvicorn, Daphne  

## Features

### Seat Reservation
- Reserve and manage seats for movie showtimes
- Check available seats in real-time
- Background payment processing and seat confirmation
- Booking confirmation emails
- Multi-region support for database sharding

### Movie Management & Search
- CRUD operations for movies, theaters, screens, and showtimes
- Full-text search across movie title, description, and genre
- Autocomplete suggestions
- Related movies and trending movies
- Multi-region caching for repeated queries
- Elasticsearch integration for fuzzy and multi-field search

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/django_movie_be.git
cd django_movie_be
``` 
### 2. Set up a virtual environment and install dependencies
```bash 
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
``` 
### 3. Configure environment variables
Create a `.env` file in the project root and add necessary environment variables (e.g., database credentials, secret keys).
```bash
cp .env.example .env
```
### 4. Set up the database
Ensure PostgreSQL is installed and running. Create the necessary databases for different regions (Asia, Europe, America).
```sql
CREATE DATABASE movie_db_asia;
CREATE DATABASE movie_db_europe;
CREATE DATABASE movie_db_america;
``` 
### 5. Run migrations
```bash
python manage.py migrate
```
### 6. Start the development server
```bash
python manage.py runserver
```
