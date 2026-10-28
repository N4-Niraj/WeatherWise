# WeatherWise

#### Video Demo: [Add your video URL here]

### Description

WeatherWise is a Python command-line weather application that lets users check current weather conditions and a four-day forecast for a chosen location. It uses the Open-Meteo API to retrieve weather data and Rich to display it in a clean, readable format.

Users can search for a city, choose between Celsius and Fahrenheit, and view information such as temperature, feels-like temperature, humidity, wind speed, precipitation, and daily forecasts. If several locations match a search, users can select the correct one.

### How It Works

The application searches for a location using the Open-Meteo Geocoding API and uses its coordinates to retrieve weather data from the Open-Meteo Forecast API. Weather codes are converted into readable descriptions and icons before the results are displayed. The code is organized into separate functions to make it easier to understand and test.

### Files

- `project.py` — Main application.
- `test_project.py` — Automated tests.
- `requirements.txt` — Required Python packages.
- `docs/project_brief.md` — Original project plan.
- `api_experiment.py` — Earlier API experiments.

### Installation and Usage

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python project.py
```

An internet connection is required to retrieve weather data.

### Running Tests

Run the tests with:

```bash
pytest test_project.py
```

### What I Learned

Building WeatherWise helped me practice working with APIs and handling errors in Python. I learned how to organize a project using functions and use third-party libraries like Requests and Rich. I also gained experience writing automated tests with pytest and using mock responses to test API behavior without relying on live requests. Overall, this project helped me improve my Python programming and problem-solving skills.