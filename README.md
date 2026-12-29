# ✈️ Aviation Weather Hazard Monitoring System

A Python-based desktop application developed as an Introduction to Information Technology (IT) project. It provides real-time weather information, aviation weather hazard alerts, weather forecasts, and airport METAR/TAF reports through a graphical user interface.

## 🚀 Features

- **Real-Time Weather Monitoring:** Retrieve current weather information for any city.
- **Aviation Hazard Detection:** Identify potential aviation weather hazards based on weather conditions.
- **5-Day Weather Forecast:** View upcoming weather conditions.
- **METAR & TAF Reports:** Retrieve aviation weather reports using ICAO airport codes.
- **Wind Speed Conversion:** Display wind speed in knots.
- **Visibility Monitoring:** Check visibility conditions and identify potential IFR conditions.
- **Search History:** Save previous weather searches and view or clear search history.
- **Weather Icons:** Display weather conditions using OpenWeatherMap icons.
- **Interactive GUI:** User-friendly desktop interface built with Tkinter.
- **Dark Theme:** Modern interface with teal accents and animated button effects.

## ⚠️ Aviation Hazard Monitoring

The application checks for several potential aviation weather hazards:

| Condition | Alert |
|---|---|
| Wind speed above 20 knots | Strong surface winds |
| Visibility below 5 km | Potential IFR conditions |
| Thunderstorm activity | Thunderstorm alert |
| Temperature ≤ 3°C with rain | Possible icing conditions |

**Note:** These are simplified educational indicators, not certified aviation weather assessments or operational flight-safety guidance.

## 🛠️ Technologies Used

- Python
- Tkinter
- Requests
- Pillow (PIL)
- OpenWeatherMap API
- Aviation Weather API

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Aviation-Weather-Hazard-Monitoring.git
```

2. Navigate to the project folder:

```bash
cd Aviation-Weather-Hazard-Monitoring
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your OpenWeatherMap API key using an environment variable.

5. Run the application:

```bash
python WeatherITproject.py
```

## 🔑 API Configuration

This project requires an OpenWeatherMap API key.

Create an account at [OpenWeatherMap](https://openweathermap.org/api) and obtain your API key.

Set the `OPENWEATHER_API_KEY` environment variable before running the application.

Never upload API keys or other private credentials to GitHub.

## 📸 Application Overview

The application provides a desktop dashboard for checking weather conditions, aviation hazard alerts, forecasts, and airport weather reports.

## 🎓 Project Information

- **Project:** Introduction to Information Technology (IT)
- **Project Title:** Aviation Weather Hazard Monitoring System
- **Programming Language:** Python
- **Application Type:** Desktop GUI Application

## ⚠️ Disclaimer

This project was developed for educational purposes. Its simplified hazard detection logic is not intended for real-world flight planning, dispatch decisions, or operational aviation safety.

## 👨‍💻 Author

**Muneeb**

[GitHub Profile](https://github.com/YOUR-USERNAME)

---

*Exploring the intersection of Python, technology, and aviation.*
