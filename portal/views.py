import copy
import json
import os
import threading
from datetime import datetime

from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render

from .data import MESS_DATA

# Path to the JSON file that stores student ratings
RATINGS_FILE = os.path.join(os.path.dirname(__file__), "ratings.json")

# Thread lock for safe concurrent writes
_lock = threading.Lock()


def _load_ratings():
    """Load all ratings from the JSON file."""
    if not os.path.exists(RATINGS_FILE):
        return {}
    try:
        with open(RATINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}


def _save_ratings(data):
    """Save all ratings to the JSON file."""
    with open(RATINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _is_open(mess):
    """Check if a mess is currently open based on its open_hours."""
    now = datetime.now().strftime("%H:%M")
    hours = mess.get("open_hours", {})
    return hours.get("open", "00:00") <= now <= hours.get("close", "23:59")


def _star_info(rating):
    """Build star display data: lists of full, half, empty stars."""
    full = int(rating)
    half = 1 if rating - full >= 0.25 else 0
    empty = 5 - full - half
    return {"full": range(full), "half": half, "empty": range(empty), "value": rating}


def _enrich_mess(mess):
    """Add computed display fields to a mess dict (deep-copied)."""
    m = copy.deepcopy(mess)
    m["is_open"] = _is_open(m)
    m["close_time"] = m.get("open_hours", {}).get("close", "")
    m["open_time"] = m.get("open_hours", {}).get("open", "")

    # Merge student ratings into the base ratings
    all_ratings = _load_ratings()
    mess_key = str(m["id"])
    if mess_key in all_ratings:
        entries = all_ratings[mess_key]
        count = len(entries)
        if count > 0:
            avg_taste = sum(e["taste"] for e in entries) / count
            avg_hygiene = sum(e["hygiene"] for e in entries) / count
            avg_value = sum(e["value_for_money"] for e in entries) / count

            # Blend: base rating weight = 2, student ratings weight = count
            base_w = 2
            m["ratings"]["taste"] = round((m["ratings"]["taste"] * base_w + avg_taste * count) / (base_w + count), 1)
            m["ratings"]["hygiene"] = round((m["ratings"]["hygiene"] * base_w + avg_hygiene * count) / (base_w + count), 1)
            m["ratings"]["value_for_money"] = round((m["ratings"]["value_for_money"] * base_w + avg_value * count) / (base_w + count), 1)

            # Recalculate overall
            m["rating"] = round((m["ratings"]["taste"] + m["ratings"]["hygiene"] + m["ratings"]["value_for_money"]) / 3, 1)
            m["rating_count"] = count
        else:
            m["rating_count"] = 0
    else:
        m["rating_count"] = 0

    m["star_info"] = _star_info(m["rating"])
    m["meal_label"] = "🌿 Veg"
    m["meal_class"] = "veg"
    return m


def home(request):
    """Home view — lists all messes with optional search filter."""
    query = request.GET.get("q", "").strip().lower()

    messes = list(MESS_DATA)

    # Filter by search query (matches name, specialty, or pros)
    if query:
        filtered = []
        for m in messes:
            if (
                query in m["name"].lower()
                or query in m["specialty"].lower()
                or any(query in p.lower() for p in m["pros"])
            ):
                filtered.append(m)
        messes = filtered

    # Enrich each mess with display data
    messes = [_enrich_mess(m) for m in messes]

    context = {
        "messes": messes,
        "query": request.GET.get("q", ""),
    }
    return render(request, "portal/home.html", context)


def mess_detail(request, mess_id):
    """Detail view — shows full info for a single mess."""
    raw = None
    for m in MESS_DATA:
        if m["id"] == mess_id:
            raw = m
            break

    if raw is None:
        raise Http404("Mess not found")

    mess = _enrich_mess(raw)

    # Check if user just submitted a rating (for success message)
    rated = request.GET.get("rated", "") == "1"

    context = {
        "mess": mess,
        "overall_stars": _star_info(mess["rating"]),
        "taste_stars": _star_info(mess["ratings"]["taste"]),
        "hygiene_stars": _star_info(mess["ratings"]["hygiene"]),
        "value_stars": _star_info(mess["ratings"]["value_for_money"]),
        "rated": rated,
    }
    return render(request, "portal/detail.html", context)


def submit_rating(request, mess_id):
    """Handle POST — save a student's category ratings for a mess."""
    if request.method != "POST":
        return redirect("portal:detail", mess_id=mess_id)

    # Validate mess exists
    exists = any(m["id"] == mess_id for m in MESS_DATA)
    if not exists:
        raise Http404("Mess not found")

    try:
        taste = int(request.POST.get("taste", 0))
        hygiene = int(request.POST.get("hygiene", 0))
        value = int(request.POST.get("value_for_money", 0))
    except (ValueError, TypeError):
        return redirect("portal:detail", mess_id=mess_id)

    # Clamp to 1-5
    taste = max(1, min(5, taste))
    hygiene = max(1, min(5, hygiene))
    value = max(1, min(5, value))

    entry = {
        "taste": taste,
        "hygiene": hygiene,
        "value_for_money": value,
        "timestamp": datetime.now().isoformat(),
    }

    with _lock:
        all_ratings = _load_ratings()
        key = str(mess_id)
        if key not in all_ratings:
            all_ratings[key] = []
        all_ratings[key].append(entry)
        _save_ratings(all_ratings)

    return redirect(f"/mess/{mess_id}/?rated=1")
