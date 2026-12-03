"""Render login.html through Django into a standalone preview file.

The result can be opened directly in a browser (file://) for a quick visual
check, without running the development server.

Usage: .venv/bin/python scripts/build_preview.py
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from django.test import Client  # noqa: E402

OUT = ROOT / "login-preview.html"
OUT.parent.mkdir(parents=True, exist_ok=True)

client = Client(HTTP_HOST="127.0.0.1")
html = client.get("/login/").content.decode("utf-8")

# Point asset URLs at the real static folder (preview lives at the repo root).
html = html.replace('href="/static/', 'href="static/')
html = html.replace('src="/static/', 'src="static/')

# Replace app routes with harmless anchors in the static preview.
html = html.replace('href="/"', 'href="login.html"')
html = html.replace('href="/announcements/"', 'href="#"')
html = html.replace('href="/officials/self-update/"', 'href="#"')
html = html.replace('href="/staff/register/"', 'href="#"')

# The preview has no backend, so do not actually submit the form.
html = html.replace(
    '<form id="loginForm" method="post"',
    '<form id="loginForm" method="post" onsubmit="return false;"',
)

# Drop anything that still looks like an unrendered Django tag (safety net).
html = re.sub(r"\{%[^%]*%\}", "", html)

OUT.write_text(html, encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)} ({len(html)} bytes)")
