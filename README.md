# 🚗 EcoRide Elite: Smart Urban Commute Prototype

![Tests](https://github.com/pranav-0712/Eco-Ride-Elite-Prototype/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![UI](https://img.shields.io/badge/UI-CustomTkinter-1f6aa5)

> A Design Thinking project tackling urban traffic congestion and short-distance
> commuting in Pune, with a working desktop prototype of the carpool
> network.

![EcoRide Elite screenshot](docs/screenshot.png)

---

## 📌 About the Project

**EcoRide** is a shared-commute concept that aims to reduce traffic congestion,
lower travel costs and make daily travel safer. It was developed using the
**5-stage Design Thinking framework**: Empathise, Define, Ideate, Prototype and Test.

Commuters in Pune deal with overcrowded buses, expensive autos and taxis, safety
concerns (especially for women) and pollution from heavy private-vehicle use.
EcoRide connects people travelling in the same direction so they can share rides
at a lower cost.

---

## 🖥️ The Prototype (this repo)

`EcoRide Elite` is a desktop app that shows the core carpool flow:

| Feature | Details |
|---------|---------|
| **Post a ride** | Driver name, number plate, origin, destination, departure time and seats |
| **Pune locations** | 13 common areas (Kothrud, Hinjewadi, Baner, Viman Nagar…), or type your own |
| **Input validation** | Required fields, origin ≠ destination, seats 1–8, time in `HH:MM AM/PM` format |
| **Live ride table** | Every posted ride with its remaining seats and status |
| **Book a seat** | Decrements seats; the ride switches to **Full** automatically at 0 |
| **Toggle status** | Put a ride **On-Hold** or make it **Active** again |
| **Remove a ride** | With a confirmation prompt |

The ride logic (`ride_manager.py`) is separate from the UI (`app.py`) and is
covered by unit tests.

### Run it

Requires **Python 3.10+** with Tkinter (included in the standard Windows and
macOS installers; on Ubuntu/Debian run `sudo apt install python3-tk`).

```bash
git clone https://github.com/pranav-0712/Eco-Ride-Elite-Prototype.git
cd Eco-Ride-Elite-Prototype
pip install -r requirements.txt
python app.py
```

### Run the tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

### Project structure

```
app.py                  CustomTkinter user interface
ride_manager.py         Ride model, validation and booking logic
tests/                  pytest unit tests for ride_manager
docs/screenshot.png     Screenshot used in this README
```

---

## 🧠 Design Thinking Process

| Stage | What We Did |
|-------|-------------|
| **Empathise** | Surveys and interviews to understand commuter pain points: overcrowding, cost, safety and inconvenience |
| **Define** | Used 5 Why Analysis to find root causes: rapid urbanisation, poor infrastructure, lack of coordinated transport |
| **Ideate** | Brainstormed solutions: more frequent buses, metro expansion, double-decker buses and smart ride-sharing |
| **Prototype** | Designed EcoRide (a ride-sharing app with verified users, real-time tracking and women's safety features) and built this desktop prototype of the carpool flow |
| **Test** | Refined the concept from user feedback: security, route optimisation, fare calculation and convenience |

---

## 🎯 Problem Statement

- Public transport in Pune is **overcrowded** and unreliable on many routes
- Metro connectivity is limited, so commuters far from stations face high costs
- People choose **private vehicles** because of discomfort and safety concerns, which worsens traffic
- Many people travel **separately to the same destination**, wasting fuel and road space
- Women face **safety barriers** to using public or informal transport at night

## 💡 Proposed Solution

A mobile app that:
1. Lets commuters post their **source, destination and preferred time**
2. **Matches** them with others on a similar route
3. Confirms a shared ride and **splits the fare**
4. Provides **real-time tracking** and in-app emergency support

---

## 🗺️ Roadmap: from prototype to full app

| Feature | Status |
|---------|--------|
| Post, book, pause and remove rides | ✅ Built (this prototype) |
| Input validation & automatic "Full" status | ✅ Built |
| Save rides between sessions (SQLite) | 🔜 Planned |
| Route matching (pair commuters going the same way) | 🔜 Planned |
| Fair fare calculation and split pricing | 🔜 Planned |
| GPS / map view and real-time tracking | 🔜 Planned |
| Verified users and women-safety preferences | 🔜 Planned |
| Emergency SOS | 🔜 Planned |

## 📊 Expected Impact

| Metric | Impact |
|--------|--------|
| 🚦 Traffic congestion | Fewer vehicles on the road |
| 💸 Travel cost | 40–60% cheaper than a solo taxi/auto |
| 🌍 Pollution | Lower fuel use per trip |
| 🔒 Safety | Verified users, live tracking, SOS |
| ♻️ Sustainability | Eco-friendly, efficient urban mobility |

---

## 👥 Team

- Pranav Joshi
- Varad Panchal
- Jay Bhosale

## 📚 References

- Survey of urban commuters in Pune, India
- Design Thinking methodology by IDEO / Stanford d.school
- 5 Why Root Cause Analysis framework

## 📜 License

Created for academic/educational purposes.
