import os
import asyncio
import html
import logging
import random
from datetime import datetime, timedelta, timezone

import httpx

from texts import LANG_NAMES, t
from compliments import (
    COMPLIMENTS, COMPLIMENTS_ENG, COMPLIMENTS_GERM, COMPLIMENTS_KYRG, COMPLIMENTS_UKR,
)

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")


def next_date(weekday: int):
    today = datetime.now().date()
    return today + timedelta(days=(weekday - today.weekday()) % 7)



async def ask_ai(prompt: str) -> str | None:
    """Возвращает текст ответа Gemini или None при ошибке."""
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        logging.warning("GEMINI_API_KEY не найден")
        return None

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    for attempt in range(4):
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                r = await client.post(url, json=payload, headers={"x-goog-api-key": key})
            if r.status_code in (429, 503):
                await asyncio.sleep(3 * (attempt + 1))
                continue
            r.raise_for_status()
            return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
        except Exception as e:
            logging.warning("Gemini error: %s %r", type(e).__name__, e)
            return None
    return None



def _client() -> httpx.AsyncClient:
   
    transport = httpx.AsyncHTTPTransport(local_address="0.0.0.0", retries=2)
    return httpx.AsyncClient(transport=transport, timeout=httpx.Timeout(30.0, connect=15.0))


async def _weather_openmeteo(weekday: int, hour: int, lat: float, lon: float) -> dict | None:
    date_str = next_date(weekday).isoformat()
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,apparent_temperature,precipitation_probability,wind_speed_10m",
        "timezone": "auto",
        "start_date": date_str,
        "end_date": date_str,
    }
    try:
        async with _client() as client:
            r = await client.get("https://api.open-meteo.com/v1/forecast", params=params)
            r.raise_for_status()
            h = r.json()["hourly"]
        i = min(hour, len(h["time"]) - 1)
        return {
            "date": date_str,
            "temp": h["temperature_2m"][i],
            "feels": h["apparent_temperature"][i],
            "precip": f"{h['precipitation_probability'][i]}%",
            "wind": h["wind_speed_10m"][i],
        }
    except Exception as e:
        logging.warning("Open-Meteo error: %s %r", type(e).__name__, e)
        return None


async def _weather_metno(weekday: int, hour: int, lat: float, lon: float) -> dict | None:
    """Запасной источник: норвежская метеослужба (api.met.no)."""
    target = next_date(weekday)
    offset = round(lon / 15)  
    want = datetime(target.year, target.month, target.day, hour, tzinfo=timezone.utc) - timedelta(hours=offset)
    try:
        async with _client() as client:
            r = await client.get(
                "https://api.met.no/weatherapi/locationforecast/2.0/compact",
                params={"lat": round(lat, 4), "lon": round(lon, 4)},
                headers={"User-Agent": "@Akbar_and_Sasha_bot"},
            )
            r.raise_for_status()
            series = r.json()["properties"]["timeseries"]

        def dist(s):
            ts = datetime.fromisoformat(s["time"].replace("Z", "+00:00"))
            return abs((ts - want).total_seconds())

        entry = min(series, key=dist)
        d = entry["data"]["instant"]["details"]
        nxt = entry["data"].get("next_1_hours") or entry["data"].get("next_6_hours") or {}
        rain = nxt.get("details", {}).get("precipitation_amount", 0)
        return {
            "date": target.isoformat(),
            "temp": d["air_temperature"],
            "feels": d["air_temperature"],
            "precip": f"{rain} mm",
            "wind": round(d.get("wind_speed", 0) * 3.6, 1),
        }
    except Exception as e:
        logging.warning("MET Norway error: %s %r", type(e).__name__, e)
        return None


async def get_weather(weekday: int, hour: int, lat: float, lon: float) -> dict | None:
    return (await _weather_openmeteo(weekday, hour, lat, lon)
            or await _weather_metno(weekday, hour, lat, lon))


async def weather_advice(lang: str, slot_label: str, weekday: int, hour: int, lat, lon) -> str:
    if lat is None or lon is None:
        return t(lang, "weather_fail")

    w = await get_weather(weekday, hour, lat, lon)
    if not w:
        return t(lang, "weather_fail")

    fallback = f"🌡 {w['temp']}°C ({w['feels']}°C) · 🌧 {w['precip']} · 💨 {w['wind']} km/h"
    prompt = (
        "You help prepare for a date. Weather data:\n"
        f"Date: {w['date']}, time slot: {slot_label}\n"
        f"Temperature: {w['temp']}°C (feels like {w['feels']}°C)\n"
        f"Precipitation: {w['precip']}\n"
        f"Wind: {w['wind']} km/h\n\n"
        "1. Briefly describe the weather for this time.\n"
        "2. Say clearly whether to dress warmer or lighter and give concrete clothing advice.\n"
        f"Answer ONLY in {LANG_NAMES[lang]}, warm and to the point, max 4 sentences. "
        "Plain text, no markdown, no asterisks."
    )
    answer = await ask_ai(prompt)
    return f"{html.escape(answer)}\n{fallback}" if answer else fallback



COMPLIMENTS_BY_LANG = {
    "ru": COMPLIMENTS,
    "en": COMPLIMENTS_ENG,
    "de": COMPLIMENTS_GERM,
    "kg": COMPLIMENTS_KYRG,
    "uk": COMPLIMENTS_UKR,
}


async def get_compliment(lang: str) -> str:
    data = COMPLIMENTS_BY_LANG.get(lang, COMPLIMENTS)
    title, text = random.choice(list(data.items()))
    if isinstance(text, list):
        text = text[0]
    return f"❤️ <b>{html.escape(title)}</b>\n\n{html.escape(text)}"


async def get_address(lat, lon) -> str:
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            r = await client.get(
                "https://nominatim.openstreetmap.org/reverse",
                params={"lat": lat, "lon": lon, "format": "json", "zoom": 18, "addressdetails": 1},
                headers={"User-Agent": "@Akbar_and_Sasha_bot"},
            )
            a = r.json().get("address", {})
        city = a.get("city") or a.get("town") or a.get("village", "")
        parts = [a.get("road", ""), a.get("house_number", ""), a.get("neighbourhood", ""),
                 a.get("suburb", ""), city, a.get("state", ""), a.get("country", "")]
        return ", ".join(p for p in parts if p) or "-"
    except Exception:
        return "-"