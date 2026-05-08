#!/usr/bin/env python3
import os
import sys
import tarfile
import urllib.request
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
XMRIG_VERSION = "6.26.0"
XMRIG_DIR = BASE_DIR / ".xmrig"
XMRIG_BIN = XMRIG_DIR / "xmrig"
XMRIG_URL = f"https://github.com/xmrig/xmrig/releases/download/v{XMRIG_VERSION}/xmrig-{XMRIG_VERSION}-linux-static-x64.tar.gz"


def read_config_file(path: Path) -> dict:
    data = {}
    if not path.exists():
        return data
    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        data[key] = value
    return data


def get_setting(name: str, default: str = "") -> str:
    # Heroku Config Vars take priority if present; otherwise config.env is used.
    if os.environ.get(name):
        return os.environ[name].strip()
    return CONFIG.get(name, default).strip()


def read_wallet_from_file() -> str:
    wallet_file = BASE_DIR / "wallet.txt"
    if not wallet_file.exists():
        return ""
    value = wallet_file.read_text(encoding="utf-8", errors="ignore").strip()
    if value.startswith("PUT_YOUR"):
        return ""
    return value


def ensure_xmrig() -> None:
    if XMRIG_BIN.exists():
        XMRIG_BIN.chmod(0o755)
        return
    XMRIG_DIR.mkdir(parents=True, exist_ok=True)
    archive = BASE_DIR / "xmrig.tar.gz"
    print(f"⬇️ Downloading XMRig {XMRIG_VERSION}...", flush=True)
    urllib.request.urlretrieve(XMRIG_URL, archive)
    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        top = members[0].name.split('/')[0]
        tar.extractall(XMRIG_DIR)
    extracted = XMRIG_DIR / top / "xmrig"
    extracted.rename(XMRIG_BIN)
    XMRIG_BIN.chmod(0o755)
    archive.unlink(missing_ok=True)
    # Clean extracted folder if empty/leftover files are not needed.


CONFIG = read_config_file(BASE_DIR / "config.env")

wallet = get_setting("XMR_WALLET")
if not wallet or wallet.startswith("PUT_YOUR"):
    wallet = read_wallet_from_file()

pool = get_setting("XMR_POOL", "pool.supportxmr.com:3333")
worker = get_setting("WORKER_NAME", "afdaa1")
threads = get_setting("XMR_THREADS", "auto")
donate = get_setting("DONATE_LEVEL", "1")

if not wallet or wallet.startswith("PUT_YOUR"):
    print("❌ XMR_WALLET غير مضبوط.", flush=True)
    print("افتح ملف config.env وضع عنوان محفظة XMR في السطر:", flush=True)
    print('XMR_WALLET="PUT_YOUR_XMR_RECEIVE_ADDRESS_HERE"', flush=True)
    print("أو ضع العنوان فقط داخل ملف wallet.txt ثم أعد النشر.", flush=True)
    sys.exit(1)

print("✅ تم العثور على عنوان XMR من الملفات/الإعدادات.", flush=True)
print(f"🌐 Pool: {pool}", flush=True)
print(f"🧩 Worker: {worker}", flush=True)
print("🚀 بدء تشغيل التعدين...", flush=True)

ensure_xmrig()

cmd = [
    str(XMRIG_BIN),
    "-o", pool,
    "-u", wallet,
    "-p", worker,
    "--coin", "monero",
    "--donate-level", donate,
]

if threads and threads.lower() != "auto":
    cmd.extend(["--threads", threads])

os.execv(cmd[0], cmd)
