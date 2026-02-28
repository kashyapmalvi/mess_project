# 🍽️ Mess-Wise — Project Documentation

> A Django-based "Mess Review & Discovery" portal for college students.  
> **No database** — all data lives in Python dicts & a JSON file.

---

## 📁 Codebase Structure

```
mymainproject/
│
├── manage.py                          # Django management script
├── db.sqlite3                         # Auto-generated (unused — no DB needed)
│
├── messwise/                          # ⚙️ Django Project Config
│   ├── __init__.py                    # Marks this as a Python package
│   ├── settings.py                    # Project settings (apps, templates, timezone)
│   ├── urls.py                        # Root URL configuration
│   ├── wsgi.py                        # WSGI entry point (for deployment)
│   └── asgi.py                        # ASGI entry point (for async deployment)
│
└── portal/                            # 🍛 Main Application
    ├── __init__.py                     # Marks this as a Python package
    ├── data.py                        # 📦 Virtual database (mess data as Python dicts)
    ├── views.py                       # 🧠 Business logic (home, detail, rating views)
    ├── urls.py                        # 🔗 App-level URL routes
    ├── ratings.json                   # 💾 Student ratings storage (auto-created)
    ├── admin.py                       # Django admin (unused)
    ├── apps.py                        # App configuration
    ├── models.py                      # Django models (unused — no DB)
    ├── tests.py                       # Test file (placeholder)
    │
    ├── templates/portal/              # 🎨 HTML Templates
    │   ├── base.html                  # Base layout (navbar, footer, CDN links)
    │   ├── home.html                  # Home page (search, mess cards grid)
    │   └── detail.html                # Detail page (menu, ratings, rating form)
    │
    └── static/portal/                 # 🎨 Static Assets
        └── style.css                  # Custom CSS (dark glassmorphism theme)
```

---

## 📄 File-by-File Explanation

### `manage.py`
- **What:** Django's command-line utility.
- **Used for:** Running the dev server (`python manage.py runserver`), creating apps, etc.
- **You never edit this file.**

---

### `messwise/settings.py`
- **What:** Central configuration for the entire Django project.
- **Key settings:**
  - `INSTALLED_APPS` — registers the `portal` app so Django discovers its templates and static files.
  - `TEMPLATES > APP_DIRS: True` — tells Django to look inside `portal/templates/` for HTML files.
  - `TIME_ZONE = "Asia/Kolkata"` — ensures the "Open/Closed" status uses Indian Standard Time.
  - `STATIC_URL = "static/"` — serves CSS/JS files from `portal/static/`.

### `messwise/urls.py`
- **What:** Root URL router for the project.
- **Code:**
  ```python
  path("", include("portal.urls"))
  ```
  This forwards **all** URLs to the `portal` app's own URL config.

---

### `portal/data.py` — The Virtual Database
- **What:** A Python list of dictionaries (`MESS_DATA`) that acts as the database.
- **Why:** No migrations, no SQLite, no setup — just edit this file to add/change messes.
- **Each mess dict contains:**

| Field              | Type   | Example                                     |
|--------------------|--------|---------------------------------------------|
| `id`               | int    | `1`                                         |
| `name`             | str    | `"Tagore Bhawan A"`                         |
| `emoji`            | str    | `"🏛️"`                                     |
| `rating`           | float  | `4.2`                                       |
| `ratings`          | dict   | `{"taste": 4.3, "hygiene": 4.2, "value_for_money": 4.0}` |
| `specialty`        | str    | `"Paneer Butter Masala & Roti"`             |
| `price_per_month`  | str    | `"₹3200"`                                  |
| `meal_type`        | str    | `"veg"`                                     |
| `today_menu`       | dict   | `{"Breakfast": "...", "Lunch": "...", "Dinner": "..."}` |
| `pros`             | list   | `["Very Clean", "Best for Paneer"]`         |
| `open_hours`       | dict   | `{"open": "07:00", "close": "22:00"}`       |

---

### `portal/views.py` — The Brain
- **What:** Contains all the logic that processes requests and returns HTML pages.
- **Key functions:**

#### `_is_open(mess)`
- Compares current time against `open_hours` to decide if a mess is open or closed.
- Returns `True` / `False`.

#### `_star_info(rating)`
- Converts a rating like `4.3` into star display data:
  - `full`: 4 filled stars ★★★★
  - `half`: 1 half star (since 0.3 ≥ 0.25)
  - `empty`: 0 empty stars
- Used by templates to render star icons.

#### `_enrich_mess(mess)`
- Deep-copies a mess dict and adds computed fields:
  - `is_open` — live open/closed status
  - `star_info` — precomputed star icons
  - `meal_label` / `meal_class` — display strings for the badge
  - `open_time` / `close_time` — extracted for template use
  - **Merges student ratings** from `ratings.json` using a weighted average  
    (base data weight = 2, student ratings weight = number of reviews)

#### `home(request)` — Home Page View
1. Reads `MESS_DATA`
2. Filters by search query (`?q=paneer`) — matches name, specialty, or vibe tags
3. Enriches each mess with live data
4. Renders `home.html`

#### `mess_detail(request, mess_id)` — Detail Page View
1. Finds the mess by `id`
2. Enriches it
3. Computes star info for all 3 rating categories
4. Checks for `?rated=1` query param (shows success banner after rating)
5. Renders `detail.html`

#### `submit_rating(request, mess_id)` — Rating POST Handler
1. Accepts POST with `taste`, `hygiene`, `value_for_money` (1–5 each)
2. Validates and clamps values
3. Appends the new rating entry to `ratings.json` (thread-safe with a lock)
4. Redirects back to the detail page with `?rated=1`

---

### `portal/urls.py` — App Routes
- **What:** Maps URL patterns to view functions.

| URL Pattern          | View Function   | Name     | Purpose              |
|----------------------|-----------------|----------|----------------------|
| `/`                  | `home`          | `home`   | Home page            |
| `/mess/<int:id>/`    | `mess_detail`   | `detail` | Mess detail page     |
| `/mess/<int:id>/rate/` | `submit_rating` | `rate`  | Submit a rating (POST) |

---

### `portal/ratings.json` — Student Ratings Storage
- **What:** Auto-created JSON file that stores every student rating.
- **Format:**
  ```json
  {
    "6": [
      {
        "taste": 5,
        "hygiene": 4,
        "value_for_money": 3,
        "timestamp": "2026-02-28T15:05:32.123456"
      }
    ]
  }
  ```
- Key = mess ID as string, Value = list of rating entries.
- **No manual editing needed** — populated automatically when students submit ratings.

---

### `portal/templates/portal/base.html` — Base Layout
- **What:** The parent template that all pages extend.
- **Includes:**
  - **Bootstrap 5 CDN** — responsive grid, cards, buttons
  - **Bootstrap Icons** — star, clock, search icons
  - **Google Fonts (Outfit)** — modern typography
  - **Custom CSS** link to `style.css`
  - **Navbar** — "🍽️ Mess-Wise" brand + "Live Status" badge
  - **Footer** — "Built with ❤ for campus food lovers"
  - `{% block content %}` — placeholder that child templates fill

### `portal/templates/portal/home.html` — Home Page
- **Extends:** `base.html`
- **Sections:**
  1. **Hero** — "Find Your Perfect Campus Mess" with gradient text
  2. **Search bar** — `GET` form submitting `?q=` query param
  3. **Results count** — "3 messes found" badge when filtering
  4. **Mess cards grid** — `{% for mess in messes %}` loop rendering Bootstrap cards
     - Each card: emoji, name, open/closed dot, star rating, review count, specialty, price, today's lunch, vibe tags
     - Clicking a card navigates to `/mess/<id>/`
  5. **Empty state** — "No messes found" with clear-filters button

### `portal/templates/portal/detail.html` — Detail Page
- **Extends:** `base.html`
- **Sections:**
  1. **Back button** — returns to home
  2. **Success alert** — green banner after successful rating submission
  3. **Header** — emoji, name, open/closed, hours, price, veg badge
  4. **Specialty banner** — gradient highlight
  5. **Today's menu** — Breakfast / Lunch / Dinner with icons
  6. **Vibe tags** — purple badges
  7. **⭐ Rate This Mess form** — 3 rows of 5 clickable stars (Taste, Hygiene, Value for Money) + gradient submit button
  8. **Ratings breakdown** — overall score, star display, review count, 3 coloured progress bars
- **JavaScript** at bottom:
  - Handles star click & hover (fills/unfills stars)
  - Form validation (ensures all 3 categories rated before submit)

---

### `portal/static/portal/style.css` — Custom Styling
- **Theme:** Dark glassmorphism with animated gradient background
- **Key design elements:**
  - CSS variables for colours, radii, transitions
  - Animated radial gradient background (`@keyframes bgShift`)
  - Glassmorphic cards with `backdrop-filter: blur(8px)` + translucent borders
  - Hover lift effect on cards (`translateY(-6px)`)
  - Pulsing green dot for "Open" status (`@keyframes pulse-green`)
  - Staggered card entry animation (`@keyframes fadeInUp`)
  - Interactive star buttons with glow effect
  - Gradient submit button with hover shadow
  - Fully responsive (`@media` queries for tablet/mobile)

---

## 🔄 Project Workflow (Request → Response)

```
Student opens browser
        │
        ▼
┌─────────────────────────────────────────┐
│  http://127.0.0.1:8000/                 │  ← Browser sends GET request
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  messwise/urls.py                       │  ← Root router
│  path("", include("portal.urls"))       │     forwards to portal app
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  portal/urls.py                         │  ← App router
│  path("", views.home)                   │     matches "/" → home()
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  portal/views.py → home()               │
│                                         │
│  1. Read MESS_DATA from data.py         │
│  2. Apply search/filter from ?q=        │
│  3. For each mess:                      │
│     a. Deep copy the dict               │
│     b. Check is_open (current time)     │
│     c. Load ratings.json                │
│     d. Blend student + base ratings     │
│     e. Compute star_info                │
│  4. Pass enriched list to template      │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  portal/templates/portal/home.html      │
│                                         │
│  Extends base.html (navbar, CSS, fonts) │
│  Loops {% for mess in messes %} to      │
│  render cards with all display data     │
└────────────────┬────────────────────────┘
                 │
                 ▼
        HTML response → Browser renders page
```

### Rating Submission Flow

```
Student clicks stars → clicks "Submit Rating"
        │
        ▼
┌─────────────────────────────────────────┐
│  POST /mess/6/rate/                     │
│  Body: taste=5, hygiene=4, value=3      │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  portal/views.py → submit_rating()      │
│                                         │
│  1. Validate mess exists                │
│  2. Parse & clamp values (1–5)          │
│  3. Load ratings.json                   │
│  4. Append new entry with timestamp     │
│  5. Save ratings.json                   │
│  6. Redirect → /mess/6/?rated=1         │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│  GET /mess/6/?rated=1                   │
│  → mess_detail() re-renders page        │
│  → Ratings are NOW blended with the     │
│    new entry, so scores update live      │
│  → Green "Thank you!" banner appears    │
└─────────────────────────────────────────┘
```

---

## 🚀 How to Run

```bash
# 1. Navigate to project
cd c:\Users\avina\OneDrive\Desktop\python_project\mymainproject

# 2. Start the dev server
python manage.py runserver

# 3. Open in browser
# → http://127.0.0.1:8000/
```

---

## 🛠️ Technologies Used

| Technology       | Purpose                                    |
|------------------|--------------------------------------------|
| **Python 3**     | Backend language                           |
| **Django 6.0**   | Web framework (views, URL routing, templates) |
| **Bootstrap 5**  | Responsive UI components (cards, grid, buttons) |
| **Bootstrap Icons** | Icon library (stars, clock, search, etc.) |
| **Google Fonts** | Outfit font family for modern typography   |
| **JSON file**    | Lightweight student ratings storage        |
| **Vanilla CSS**  | Dark glassmorphism theme with animations   |
| **Vanilla JS**   | Interactive star rating form               |
