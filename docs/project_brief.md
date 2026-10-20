# WeatherWise — Project Brief

**Status:** Draft v0.1  
**Project type:** Python command-line application

## 1. Project Overview

WeatherWise is a command-line application that retrieves current weather information for a user-selected location and presents it in a clear, readable format.

The project is intended both to provide a useful tool and to develop practical software engineering skills, including API integration, modular design, testing, Git, documentation, and release management.

## 2. Target User and Problem

**Target user:** Anyone who wants to check current weather from a terminal.

**Problem:** Raw weather API responses are not convenient for everyday use. WeatherWise translates API data into a concise, understandable report.

## 3. Minimum Viable Product (MVP)

WeatherWise must:

1. Ask the user for a city name, with an optional country.
2. Resolve the input into a geographic location using the Open-Meteo Geocoding API.
3. Prompt the user to choose among multiple plausible location matches when necessary.
4. Retrieve current weather using the Open-Meteo Forecast API.
5. Allow the user to choose Celsius or Fahrenheit.
6. Display available current temperature, feels-like temperature, humidity, wind speed, and precipitation.
7. Convert weather codes into readable descriptions.
8. Identify the selected location in the final report.
9. Handle invalid input, unknown locations, missing data, and API or network failures gracefully.

## 4. Out of Scope

The initial release will not include:

- Hourly or multi-day forecasts
- A graphical or web interface
- User accounts or a database
- Saved locations or weather history
- Notifications or background updates
- AI-generated weather advice

These features can be reconsidered after the core application is complete.

## 5. User Flow

1. Start WeatherWise.
2. Enter a city and optionally a country.
3. Resolve the location.
4. Select a matching location if multiple plausible results exist.
5. Choose Celsius or Fahrenheit.
6. Retrieve and format the current weather.
7. Display the report or an actionable error message.

## 6. Acceptance Criteria

- **AC-01:** The application accepts a city name and optional country.
- **AC-02:** The application resolves the input to geographic coordinates.
- **AC-03:** Ambiguous matches are presented for user selection.
- **AC-04:** Weather data corresponds to the selected location.
- **AC-05:** Temperature is displayed in the chosen unit, with correct conversion.
- **AC-06:** Available humidity, wind speed, feels-like temperature, and precipitation are displayed with appropriate units.
- **AC-07:** Supported weather codes have readable descriptions.
- **AC-08:** Invalid input, unknown locations, network failures, API errors, and missing values are handled appropriately.
- **AC-09:** Automated tests cover normal behavior and important failure cases without depending on live API responses.
- **AC-10:** The README explains installation, configuration if needed, and how to run the application.
- **AC-11:** The project meets the CS50P final-project requirements, including the required functions, tests, dependencies, and demonstration video.

## 7. Technical Constraints

- Language: Python
- Interface: Command line
- Weather provider: Open-Meteo
- HTTP client: `requests`
- Testing: `pytest`
- Version control: Git and GitHub
- Dependencies: `requirements.txt`

The implementation must also satisfy the CS50P project requirements.

## 8. Quality Standards

WeatherWise should prioritize:

- Clear function responsibilities
- Readable, maintainable code
- Appropriate error handling
- Automated tests
- Accurate units and meaningful output
- Reproducible setup instructions
- Small, understandable Git commits

## 9. Definition of Done

The project is complete when the acceptance criteria are satisfied, tests pass, the application can be run by another developer using the README, and the repository contains the required documentation and demonstration video.

## 10. Change Management

Any proposed feature or scope change must be evaluated against the project's learning goals, available time, and existing acceptance criteria. Agreed changes should be reflected in this brief and the development plan.
