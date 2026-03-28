import time
from datetime import date, datetime, timedelta, timezone


# --- now / UTC ---
local_now = datetime.now()
utc_now = datetime.now(timezone.utc)


# --- parse ISO string ---
dt = datetime.fromisoformat("2026-03-28T12:00:00+00:00")


# --- format ---
s = local_now.strftime("%Y-%m-%d %H:%M:%S")
d_only = date.today().isoformat()


# --- timedelta ---
later = local_now + timedelta(days=7, hours=3)
delta = later - local_now
seconds = int(delta.total_seconds())


# --- UNIX timestamp ---
ts = time.time()
dt_from_ts = datetime.fromtimestamp(ts, tz=timezone.utc)


# --- sleep (call explicitly; not at import) ---
if __name__ == "__main__":
    time.sleep(0.1)
