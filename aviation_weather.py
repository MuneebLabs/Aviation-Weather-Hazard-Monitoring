import tkinter as tk
from tkinter import Toplevel, messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
from datetime import datetime
import os
import math

# ================= CONFIG =================
API_KEY = "9aca691d6cab60527f0b3639e2698983"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
ICON_URL = "https://openweathermap.org/img/wn/"
HISTORY_FILE = "history.txt"

METAR_URL = "https://aviationweather.gov/api/data/metar"
TAF_URL = "https://aviationweather.gov/api/data/taf"
# =========================================

# ================= THEME =================
BG = "#121212"
FG = "#ffffff"
BTN_BG = "#1f1f1f"
ACCENT = "#00ADB5"
WARNING = "#ff5252"
SAFE = "#4CAF50"
# =========================================

# ================= UTILS =================
def save_history(city):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"{datetime.now()} - {city}\n")

def clear_history():
    open(HISTORY_FILE, "w").close()
    messagebox.showinfo("History", "Search history cleared")

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return "#%02x%02x%02x" % rgb

def animate_color(widget, start, end, steps=10, delay=20):
    r1, g1, b1 = hex_to_rgb(start)
    r2, g2, b2 = hex_to_rgb(end)
    dr = (r2 - r1) / steps
    dg = (g2 - g1) / steps
    db = (b2 - b1) / steps

    def step(i=0):
        if i > steps:
            return
        nr = int(r1 + dr * i)
        ng = int(g1 + dg * i)
        nb = int(b1 + db * i)
        widget.config(bg=rgb_to_hex((nr, ng, nb)))
        widget.after(delay, step, i+1)

    step()

def on_hover(widget):
    animate_color(widget, BTN_BG, ACCENT)

def off_hover(widget):
    animate_color(widget, widget['bg'], BTN_BG)
# =========================================

# ================= AVIATION HAZARD LOGIC =================
def aviation_hazard_analysis(data):
    hazards = []

    wind_speed = data["wind"]["speed"] * 1.94384
    visibility = data.get("visibility", 10000) / 1000
    temp = data["main"]["temp"]
    clouds = data["weather"][0]["description"].lower()

    if wind_speed > 20:
        hazards.append("⚠ Strong surface winds (>20 kt)")

    if visibility < 5:
        hazards.append("⚠ Low visibility (IFR conditions)")

    if "thunderstorm" in clouds:
        hazards.append("⚠ Thunderstorm activity detected")

    if temp <= 3 and "rain" in clouds:
        hazards.append("⚠ Possible airframe icing conditions")

    if not hazards:
        hazards.append("✅ No significant aviation weather hazards")

    return hazards
# =========================================

# ================= WEATHER =================
def get_weather():
    city = city_entry.get().strip()
    if city == "":
        messagebox.showwarning("Input Error", "Enter city name")
        return

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    r = requests.get(WEATHER_URL, params=params)

    if r.status_code != 200:
        messagebox.showerror("Error", "City not found")
        return

    data = r.json()
    save_history(city)

    icon_code = data["weather"][0]["icon"]
    icon_data = requests.get(f"{ICON_URL}{icon_code}@2x.png").content
    img = Image.open(BytesIO(icon_data))
    icon = ImageTk.PhotoImage(img)
    icon_label.config(image=icon)
    icon_label.image = icon

    result_label.config(text=f"""
City: {data['name']}
Temperature: {data['main']['temp']} °C
Humidity: {data['main']['humidity']} %
Wind Speed: {round(data['wind']['speed']*1.94,1)} kt
Visibility: {data.get('visibility',0)/1000} km
Condition: {data['weather'][0]['description'].capitalize()}
""")

    hazards = aviation_hazard_analysis(data)
    hazard_text.config(
        text="\n".join(hazards),
        fg=WARNING if "⚠" in hazards[0] else SAFE
    )
# =========================================

# ================= FORECAST =================
def show_forecast():
    city = city_entry.get().strip()
    if city == "":
        messagebox.showwarning("Input Error", "Enter city name")
        return

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    data = requests.get(FORECAST_URL, params=params).json()

    win = Toplevel(root)
    win.title("5-Day Forecast")
    win.configure(bg=BG)
    win.geometry("380x420")

    for i in range(0, 40, 8):
        d = data["list"][i]
        tk.Label(
            win,
            text=f"{d['dt_txt'][:10]} | {d['main']['temp']}°C | {d['weather'][0]['description']}",
            bg=BG, fg=FG, pady=6
        ).pack()
# =========================================

# ================= METAR / TAF =================
def show_metar_taf():
    city = city_entry.get().strip()
    if city == "":
        messagebox.showwarning("Input Error", "Enter ICAO airport code (e.g. KJFK)")
        return

    metar_params = {"ids": city, "format": "raw", "hours": 2}
    taf_params = {"ids": city, "format": "raw"}

    try:
        metar = requests.get(METAR_URL, params=metar_params).text.strip()
        taf = requests.get(TAF_URL, params=taf_params).text.strip()
    except:
        messagebox.showerror("Error", "Failed to retrieve METAR / TAF")
        return

    win = Toplevel(root)
    win.title("METAR / TAF")
    win.configure(bg=BG)
    win.geometry("520x420")

    tk.Label(win, text="✈️ METAR", font=("Segoe UI", 14, "bold"),
             bg=BG, fg=ACCENT).pack(pady=5)

    tk.Label(win, text=metar or "No METAR data available",
             bg=BG, fg=FG, wraplength=480,
             justify="left", font=("Consolas", 11)).pack(padx=10, pady=10)

    tk.Label(win, text="✈️ TAF", font=("Segoe UI", 14, "bold"),
             bg=BG, fg=ACCENT).pack(pady=5)

    tk.Label(win, text=taf or "No TAF data available",
             bg=BG, fg=FG, wraplength=480,
             justify="left", font=("Consolas", 11)).pack(padx=10, pady=10)
# =========================================

# ================= HISTORY =================
def show_history():
    if not os.path.exists(HISTORY_FILE) or os.path.getsize(HISTORY_FILE) == 0:
        messagebox.showinfo("History", "No history found")
        return

    win = Toplevel(root)
    win.title("Search History")
    win.configure(bg=BG)
    win.geometry("420x300")

    with open(HISTORY_FILE) as f:
        tk.Label(win, text=f.read(), bg=BG, fg=FG,
                 justify="left").pack(padx=10, pady=10)
# =========================================

# ================= GUI =================
root = tk.Tk()
root.title("Aviation Weather Hazard Monitoring System")
root.geometry("520x760")
root.configure(bg=BG)
root.resizable(False, False)

tk.Label(
    root,
    text="✈️ Aviation Weather Hazard Monitoring",
    font=("Segoe UI", 18, "bold"),
    bg=BG, fg=ACCENT
).grid(row=0, column=0, columnspan=2, pady=20)

city_entry = tk.Entry(
    root, font=("Segoe UI", 12),
    bg="#1e1e1e", fg=FG,
    insertbackground=FG, width=34
)
city_entry.grid(row=1, column=0, columnspan=2, pady=10)
city_entry.insert(0, "Enter City / ICAO Code")

icon_label = tk.Label(root, bg=BG)
icon_label.grid(row=2, column=0, columnspan=2)

result_label = tk.Label(
    root, bg=BG, fg=FG,
    font=("Segoe UI", 11),
    justify="left"
)
result_label.grid(row=3, column=0, columnspan=2, pady=10)

tk.Label(
    root, text="Aviation Hazard Alerts",
    font=("Segoe UI", 13, "bold"),
    bg=BG, fg=ACCENT
).grid(row=4, column=0, columnspan=2, pady=5)

hazard_text = tk.Label(
    root, bg=BG, fg=SAFE,
    font=("Segoe UI", 11),
    justify="left"
)
hazard_text.grid(row=5, column=0, columnspan=2, pady=10)

def create_button(text, command, r, c):
    btn = tk.Button(
        root, text=text, command=command,
        bg=BTN_BG, fg=FG,
        font=("Segoe UI", 11),
        activebackground=ACCENT,
        highlightthickness=2,
        highlightbackground=ACCENT,
        bd=0, width=22
    )
    btn.grid(row=r, column=c, padx=10, pady=10)
    btn.bind("<Enter>", lambda e: on_hover(btn))
    btn.bind("<Leave>", lambda e: off_hover(btn))
    return btn

create_button("Get Weather & Hazards", get_weather, 6, 0)
create_button("5-Day Forecast", show_forecast, 6, 1)
create_button("Search History", show_history, 7, 0)
create_button("Clear History", clear_history, 7, 1)
create_button("METAR / TAF", show_metar_taf, 8, 0)
create_button("Exit", root.destroy, 8, 1)

root.mainloop()
