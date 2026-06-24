# 🌤️ Weather API Microservice

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)

A professional microservice for fetching weather data, built with **FastAPI**. The project is highly optimized for heavy loads thanks to a two-tier caching system using **Redis**, which minimizes requests to the external weather API and drastically improves response times.

## 🚀 Key Features

- **Current Weather**: get detailed data on temperature, humidity, UV index, wind speed, and more.
- **Weather by Date**: fetch historical data or forecasts for a specific day.
- **Weekly Forecast (Pagination)**: flexible queries for multiple days ahead (up to 15 days).
- **Smart Caching (Redis)**: two-tier cache architecture (fast cache for Pydantic models + deep cache for raw data from the external API).
- **Rate Limiting**: protection against abuse and DDoS (5 requests per minute) using `slowapi`.
- **CORS**: pre-configured for secure frontend requests.
- **Healthcheck**: monitoring endpoint for Redis connection status and API health.
- **Advanced Logging**: integrated `loguru` for convenient monitoring of events and errors.

## 📁 Project Architecture

The project is built using a strict multi-layered architecture:
```text
weather-api/
├── app/
│   ├── clients/       # External service integrations (Redis, External Weather API)
│   ├── core/          # Configuration, Rate Limiter, Error Handlers (Exceptions)
│   ├── routes/        # Controllers (Endpoints)
│   ├── schemas/       # Pydantic models (validation and Swagger examples)
│   └── services/      # Business logic (data processing, cache management)
├── tests/             # Unit tests (Pytest)
├── Dockerfile         # Docker image instructions
├── docker-compose.yaml# Launch Redis + API in containers
├── requirements.txt   # Dependencies
└── .env               # Environment variables (configuration)
```

## 🛠️ Setup and Installation

### Option 1: Run via Docker (Recommended)
If you have Docker and Docker Compose installed, running the project takes just one command.

```bash
docker-compose up --build
```
The server will be available at: `http://localhost:8000`

### Option 2: Local Setup (Without Docker)
1. **Clone the repository and enter the directory:**
   ```bash
   git clone <your-link>
   cd weather-api
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure the `.env` file:**
   Make sure the `.env` file contains the correct environment variables, specifically a valid `REDIS_URL` and `WEATHER_API_KEY`.
5. **Run the server:**
   ```bash
   uvicorn app.main:app --reload
   ```

## 📚 API Documentation (Swagger)

FastAPI automatically generates beautiful interactive documentation with request and response examples.
After starting the server, go to:
👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

### Main Endpoints
- `GET /health` — Check API and Redis status.
- `GET /api/weather/{city}` — Current weather.
- `GET /api/weather/{city}/{date}` — Weather for a specific date (YYYY-MM-DD).
- `GET /api/weather/forecast/{city}?days={1-15}` — Forecast for a specified number of days (default is 15).

## 🧪 Testing

The project is covered by unit tests using `pytest` and `pytest-asyncio`. 
To run the tests locally:
```bash
python -m pytest tests/
```

## 🔒 Security
- Thanks to `slowapi`, users/bots are limited to 5 requests per minute for weather endpoints.
- Important database keys and passwords are securely hidden in `.env`.
- HTTP error interception is configured (for instance, when the external API returns `404 Not Found`), ensuring the client receives a clean, readable response instead of a system `500 Internal Server Error`.
