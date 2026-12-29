# ✈️ Aviation Weather Hazard Monitoring System

A Python-based desktop application developed as an Introduction to Information Technology (IT) project. It provides real-time weather information, aviation weather hazard alerts, weather forecasts, and airport METAR/TAF reports through an interactive graphical user interface.

## 🚀 Features

- 🌤️ **Real-Time Weather Monitoring:** Retrieve current weather information for any city.
- ⚠️ **Aviation Hazard Detection:** Identify potential aviation weather hazards based on weather conditions.
- 📅 **5-Day Weather Forecast:** View upcoming weather conditions.
- 🛫 **METAR & TAF Reports:** Retrieve aviation weather reports using ICAO airport codes.
- 💨 **Wind Speed Conversion:** Display wind speed in knots.
- 👁️ **Visibility Monitoring:** Check visibility conditions and identify potential IFR conditions.
- 🕘 **Search History:** Save previous weather searches and view or clear search history.
- 🌦️ **Weather Icons:** Display weather conditions using OpenWeatherMap icons.
- 🖥️ **Interactive GUI:** User-friendly desktop interface built with Tkinter.
- 🌙 **Dark Theme:** Modern interface with teal accents and animated button effects.

## 🇵🇰 Example Pakistani Airport Codes

The application uses **ICAO airport codes** to retrieve METAR and TAF reports.

Here are some examples of major airports in Pakistan:

| Airport | City | ICAO Code | IATA Code |
|---|---|---|---|
| Faisalabad International Airport | Faisalabad | `OPFA` | `LYP` |
| Islamabad International Airport | Islamabad | `OPIS` | `ISB` |
| Allama Iqbal International Airport | Lahore | `OPLA` | `LHE` |
| Jinnah International Airport | Karachi | `OPKC` | `KHI` |

💡 **Tip:** Use ICAO codes (e.g., `OPIS`, `OPLA`) when searching for airport METAR/TAF reports. IATA codes are included for reference.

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

- 🐍 Python
- 🖥️ Tkinter
- 🌐 Requests
- 🖼️ Pillow (PIL)
- ☁️ OpenWeatherMap API
- ✈️ Aviation Weather API

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/MuneebLabs/Aviation-Weather-Hazard-Monitoring.git
```

### 2. Navigate to the Project Folder

```bash
cd Aviation-Weather-Hazard-Monitoring
```

### 3. Install Required Libraries

```bash
pip install requests pillow
```

**Note:** Tkinter is included with most standard Python installations.

### 4. Run the Application

```bash
python aviation_weather.py
```

## 📸 Application Overview

The application provides a desktop dashboard for checking:

- 🌤️ Current weather conditions.
- ⚠️ Aviation hazard alerts.
- 📅 5-day weather forecasts.
- 🛫 Airport METAR and TAF reports.
- 🕘 Previous weather searches.

## 🎓 Project Information

- **Project:** Introduction to Information Technology (IT)
- **Project Title:** Aviation Weather Hazard Monitoring System
- **Programming Language:** Python
- **Application Type:** Desktop GUI Application

## ⚠️ Disclaimer

This project was developed for educational purposes. Its simplified hazard detection logic is not intended for real-world flight planning, dispatch decisions, or operational aviation safety.

## 👨‍💻 Author

**Muneeb**

🎓 BS Avionics Engineering Student  
💻 Python & Aviation Technology Enthusiast

🔗 [GitHub Profile](https://github.com/MuneebLabs)
