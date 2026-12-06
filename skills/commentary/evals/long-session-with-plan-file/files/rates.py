import json
import urllib.request

API_URL = "https://api.example.com/rates?base={base}"
_cache = {}


def get_rate(base: str, quote: str) -> float:
    if (base, quote) not in _cache:
        with urllib.request.urlopen(API_URL.format(base=base), timeout=10) as resp:
            rates = json.load(resp)["rates"]
        for q, r in rates.items():
            _cache[(base, q)] = r
    return _cache[(base, quote)]


def convert(amount_cents: int, base: str, quote: str) -> int:
    return round(amount_cents * get_rate(base, quote))
