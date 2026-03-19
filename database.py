import json
import os

DATA_DIR = os.getenv("DATA_DIR", os.path.join(os.path.dirname(__file__), "data"))
DATA_FILE = os.path.join(DATA_DIR, "users.json")


def _default_user() -> dict:
    return {
        "coins": 0,
        "messages": 0,
        "win_streak": 0,
        "loss_streak": 0,
    }


def _load() -> dict:
    """Load the users.json file and return it as a dict."""
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
        except json.JSONDecodeError:
            return {}


def _save(data: dict) -> None:
    """Save the given dict to users.json."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _ensure_user(data: dict, key: str) -> tuple[dict, bool]:
    """
    Ensure a user exists and has every default field.
    Returns (user_data, changed).
    """
    changed = False
    defaults = _default_user()

    if key not in data or not isinstance(data[key], dict):
        data[key] = defaults.copy()
        return data[key], True

    user = data[key]
    for field, default_value in defaults.items():
        if field not in user:
            user[field] = default_value
            changed = True

    return user, changed


def get_user(user_id: int) -> dict:
    """Return user data dict; creates a new entry if the user doesn't exist."""
    data = _load()
    key = str(user_id)
    user, changed = _ensure_user(data, key)
    if changed:
        _save(data)
    return user


def add_coins(user_id: int, amount: int) -> dict:
    """Add coins to a user's balance and return updated user data."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["coins"] += amount
    _save(data)
    return user


def remove_coins(user_id: int, amount: int) -> dict:
    """Remove coins from a user's balance and return updated user data."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["coins"] = max(0, user["coins"] - amount)
    _save(data)
    return user


def add_message(user_id: int) -> dict:
    """Increment a user's message count by 1 and return updated user data."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["messages"] += 1
    _save(data)
    return user


def reset_messages(user_id: int) -> dict:
    """Reset a user's message count to 0 and return updated user data."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["messages"] = 0
    _save(data)
    return user


def record_win(user_id: int) -> dict:
    """Increase win streak and reset loss streak."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["win_streak"] += 1
    user["loss_streak"] = 0
    _save(data)
    return user


def record_loss(user_id: int) -> dict:
    """Increase loss streak and reset win streak."""
    data = _load()
    key = str(user_id)
    user, _ = _ensure_user(data, key)
    user["loss_streak"] += 1
    user["win_streak"] = 0
    _save(data)
    return user


def get_top_coins(limit: int = 10) -> list[tuple[str, int]]:
    """Return a list of (user_id, coins) tuples sorted by coins descending."""
    data = _load()
    sorted_users = sorted(data.items(), key=lambda x: x[1].get("coins", 0), reverse=True)
    return [(uid, info.get("coins", 0)) for uid, info in sorted_users[:limit]]


def get_top_messages(limit: int = 10) -> list[tuple[str, int]]:
    """Return a list of (user_id, messages) tuples sorted by messages descending."""
    data = _load()
    sorted_users = sorted(data.items(), key=lambda x: x[1].get("messages", 0), reverse=True)
    return [(uid, info.get("messages", 0)) for uid, info in sorted_users[:limit]]