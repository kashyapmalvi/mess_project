# 🍽️ MessWise — Campus Mess Discovery & Rating Portal

Ever stood in the hostel corridor at 7 PM wondering which mess actually has decent food tonight? That's exactly why MessWise exists.

MessWise is a Django web app built to help hostel students browse, compare, and rate campus mess facilities — all in one place. No more asking around or eating somewhere disappointing. Just open the app, check what's cooking, and make an informed choice.

---

## What It Does

At its core, MessWise is pretty simple: it lists all the messes on campus and gives students the tools to find the right one for them.

**Browse all messes** — See every mess at a glance, with their specialty dishes, monthly pricing, today's menu, and whether they're currently open or closed.

**Search by what matters to you** — Looking for something budget-friendly? Type "cheap." Want South Indian food? Search for it. The search works across mess names, specialties, and listed advantages.

**Check the daily menu** — Each mess shows its full Breakfast, Lunch, and Dinner menu for the day, so you know exactly what you're walking into.

**Rate and read ratings** — Students can rate each mess on three things: taste, hygiene, and value for money. The app combines base ratings with real student submissions to keep the scores fair and up to date.

**Live open/closed status** — The app checks the current time against each mess's operating hours and tells you if it's open right now.

---

## How the Rating System Works

This is probably the most interesting part of the project. Ratings aren't just a simple average — there's a bit of logic behind them.

Each mess starts with a base rating built into the dataset. When students submit their own ratings, the system blends those in using a weighted formula:

```
Final Rating = (Base Rating × 2 + Student Ratings × count) ÷ (2 + count)
```

This means the base rating doesn't get completely wiped out by a handful of new votes, but over time, student feedback takes over. The overall score is then recalculated from the three category averages (taste, hygiene, value for money).

---

## Project Structure

```
mess_project/
│
├── messwise/               # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── portal/                 # The main app
│   ├── views.py            # All the logic lives here
│   ├── data.py             # The mess dataset (acts as a virtual database)
│   ├── urls.py
│   ├── ratings.json        # Where student ratings are stored
│   │
│   ├── templates/portal/
│   │   ├── base.html
│   │   ├── home.html       # Mess listing page
│   │   └── detail.html     # Individual mess page
│   │
│   └── static/portal/
│       └── style.css
│
├── manage.py
├── db.sqlite3
└── PROJECT_DOCUMENTATION.md
```

A quick note on the architecture: mess data lives in `data.py` as a Python list of dictionaries — essentially a virtual database. Student ratings are stored separately in `ratings.json`. This keeps things lightweight and avoids needing a full database setup for the data that doesn't change often.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS |
| Rating Storage | JSON file |
| Database | SQLite (Django default) |
| Version Control | Git |

---

## Getting Started

**1. Clone the repo**
```bash
git clone https://github.com/kashyapmalvi/mess_project.git
cd mess_project
```

**2. Install Django**
```bash
pip install django
```

**3. Run migrations**
```bash
python manage.py migrate
```

**4. Start the server**
```bash
python manage.py runserver
```

**5. Open in your browser**
```
http://127.0.0.1:8000/
```

That's it. No complex setup, no environment variables to configure.

---

## Sample Data

Here's what a mess entry looks like inside `data.py`:

```python
{
    "id": 6,
    "name": "Azad Bhawan",
    "emoji": "🏢",
    "rating": 4.4,
    "ratings": {"taste": 4.5, "hygiene": 4.4, "value_for_money": 4.2},
    "specialty": "Mughlai Paneer & Naan",
    "price_per_month": "₹3500",
    "today_menu": {
        "Breakfast": "Moong Dal Cheela, Green Chutney",
        "Lunch": "Mughlai Paneer, Naan, Raita",
        "Dinner": "Palak Paneer, Tandoori Roti, Halwa",
    },
    "pros": ["Premium Quality", "AC Dining", "Best Weekend Menu"],
    "open_hours": {"open": "07:00", "close": "23:00"},
}
```

And a rating entry in `ratings.json`:

```json
{
  "6": [
    {
      "taste": 5,
      "hygiene": 4,
      "value_for_money": 4,
      "timestamp": "2026-03-08T10:30:00"
    }
  ]
}
```

---

## What's Currently in the Dataset

The app comes pre-loaded with 8 campus messes, all vegetarian:

| Mess | Specialty | Price/Month |
|---|---|---|
| Tagore Bhawan A | Paneer Butter Masala | ₹3200 |
| Tagore Bhawan B | Chole Bhature & Lassi | ₹3200 |
| Teras Bhawan | South Indian Thali | ₹2800 |
| Atal Bhawan | Dal Makhani & Jeera Rice | ₹2500 |
| Shastri Bhawan | Rajasthani Thali | ₹3000 |
| Azad Bhawan | Mughlai Paneer & Naan | ₹3500 |
| Rani Laxmi Bai | Unlimited Thali | ₹2200 |
| Medical Mess | Balanced Nutrition Thali | ₹3800 |

---

## Ideas for Future Work

A few things that would make this more complete:

- Student login so ratings can be tied to accounts (and prevent duplicate voting)
- Mess owner dashboard to update menus daily
- A comparison page to view two or three messes side-by-side
- Food photos uploaded by students
- Meal booking or subscription management
- A simple recommendation engine ("Based on your preferences, try...")

---

## Author

**Kashyap Malvi**  
GitHub: [github.com/kashyapmalvi](https://github.com/kashyapmalvi)

**Adhithyan Vijaykumar Nair**  
GitHub: [github.com/Nair-Adhithyan-Vijaykumar](https://github.com/Nair-Adhithyan-Vijaykumar)

**Mihir**  
GitHub: [github.com/Mihir2842](https://github.com/Mihir2842)
---

*Built as an academic project. Feel free to fork, extend, or use it as a starting point for your own campus tools.*
