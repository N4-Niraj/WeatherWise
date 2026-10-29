# WeatherWise

#### Video Demo: https://youtu.be/mwVA0QlKr28

#### Description

WeatherWise is a command-line weather application I built for CS50's Introduction to Programming with Python. It lets users search for a city or town and view its current weather along with a four-day forecast.

I wanted to build something useful while learning how to work with APIs and bring different parts of a Python program together. The application uses Open-Meteo to find locations and retrieve weather data. If a search returns multiple locations, users can choose the one they want. They can also choose between Celsius and Fahrenheit.

The current weather section shows the temperature, feels-like temperature, humidity, wind speed, precipitation, and whether it is day or night. The forecast shows the expected weather conditions, daily high and low temperatures, and precipitation for the next four days.

I used Requests to fetch data from the APIs and Rich to make the terminal output easier to read. Rather than printing raw data, WeatherWise displays weather descriptions, icons, and a formatted forecast table. I decided to keep it as a command-line application so I could focus on Python and the logic behind the program instead of spending time building a graphical interface.

#### Files

- **`project.py`** — Contains the main application code, including the functions for searching locations, retrieving weather data, validating input, and displaying weather information. The `main()` function brings everything together.
- **`test_project.py`** — Contains the automated tests for the project's main functions. I used pytest and mock responses to test things like weather descriptions, icons, forecast formatting, input validation, and API behavior without always needing to make real API requests.
- **`requirements.txt`** — Lists the external packages needed to run the application, including Requests and Rich.
- **`README.md`** — Provides instructions for installing, running, and testing WeatherWise, along with an explanation of its features and design.

#### Design Choices

I split the code into smaller functions instead of putting everything into one large block. This made it easier to follow what each part does and test individual pieces of the application.

I chose Open-Meteo because it provides the location and weather data I needed without requiring an API key. I also used Rich to improve the appearance of the output while keeping everything in the terminal.

Including a four-day forecast was another choice I made because I wanted users to see more than just the current weather.

#### Installation and Usage

You'll need Python 3, pip, and an active internet connection. Open a terminal in the project directory and install the required packages:

```bash
pip install -r requirements.txt
```

Then start the application:

```bash
python project.py
```

Follow the prompts to enter a location, select a matching result if necessary, and choose your preferred temperature unit.

#### Testing

To run the tests, execute:

```bash
pytest test_project.py
```

The tests check important parts of the application and help catch errors when something changes. Using mock responses also lets me test API-related behavior without depending entirely on live API requests.

#### What I Learned

Working on WeatherWise gave me practical experience with APIs, error handling, and organizing code into functions. I also got to work with libraries like Requests and Rich and learn how to write automated tests with pytest.

One of the most useful parts of this project was seeing how separate pieces of code work together to make a complete application. It helped me become more comfortable building something from scratch and figuring things out when they didn't work as expected.