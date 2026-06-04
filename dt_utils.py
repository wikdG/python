"""
dt_utils.py

Datetime. dates, times.
"""

import datetime as dt
from datetime import tzinfo
from zoneinfo import ZoneInfo


DEFAULT_TZ = "Europe/Helsinki"

FORMATS = {
    "eu_date": "%d/%m/%Y",
    "us_date": "%m/%d/%Y",
    "iso_date": "%Y/%m/%d",

    "eu_datetime": "%d/%m/%Y, %H:%M",
    "us_datetime": "%d %b %Y, %I:%M %p",
    "iso_datetime": "%Y/%m/%d, %X",

    "24": "%H:%M",
    "12": "%I:%M %p",
    
    "filename": "%Y%m%d_%H%M%S",         # 20260604_153045
    "filename_ms": "%Y%m%d_%H%M%S_%f",   # 20260604_153045_123456
    "log": "%Y-%m-%d %H:%M:%S %Z",       # 2026-06-04 15:30:45 EEST
}

now = dt.datetime.now()

def from_epoch(
    seconds: int | float,
    tz: str | dt.tzinfo | None = None,
) -> dt.datetime:
    """
    Convert epoch seconds to timezone-aware datetime.
    """
    date_time = dt.datetime.fromtimestamp(seconds, tz=tz)
    return date_time



def get_US_full(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["us_datetime"])

def get_EU_full(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["eu_datetime"])

def get_ISO_full(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["iso_datetime"])

def get_US_date(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["us_date"])

def get_EU_date(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["eu_date"])

def get_ISO_date(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["iso_date"])

def get_time_24(systime: dt.datetime | None = None) -> str:
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["24"])

def get_time_12(systime: dt.datetime | None = None) -> str: 
    if systime is None:
        systime = now
    return systime.strftime(FORMATS["12"])



eu_date = now.strftime(FORMATS["eu_date"])
us_date = now.strftime(FORMATS["us_date"])
iso_date = now.strftime(FORMATS["iso_date"])

datetime_eu = now.strftime(FORMATS["eu_datetime"])
datetime_us = now.strftime(FORMATS["us_datetime"])
datetime_iso = now.strftime(FORMATS["iso_datetime"])

time_24 = now.strftime(FORMATS["24"])
time_12 = now.strftime(FORMATS["12"])


def resolve_tz(tz: str | tzinfo | None = None) -> tzinfo:
    """
    Convert a timezone string into a tzinfo object.

    Examples:
        resolve_tz("UTC")
        resolve_tz("Europe/Helsinki")
        resolve_tz(timezone.utc)

    If tz is None, DEFAULT_TZ is used.
    """
    if tz is None:
        tz = DEFAULT_TZ
    if isinstance(tz, str):
        return ZoneInfo(tz)
    return tz


if __name__ == "__main__":
    # print(get_US())

    # print(resolve_tz("Europe/Helsinki"))
    # print(now)
    print(from_epoch(1799569720).isoweekday())
    print(get_EU_full())
    print(get_US_full())
    print(get_ISO_full())
    print(get_EU_date())
    print(get_US_date())
    print(get_ISO_date())
    print(get_time_24())
    print(get_time_12())