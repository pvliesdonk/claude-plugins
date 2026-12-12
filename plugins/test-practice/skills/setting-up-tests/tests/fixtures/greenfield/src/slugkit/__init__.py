"""Turn titles into URL slugs, and check that a slug's URL answers."""

from __future__ import annotations

import re
import unicodedata

import httpx


def slugify(title: str) -> str:
    """Return a lowercase ASCII slug for *title*."""
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def is_live(base_url: str, slug: str, client: httpx.Client | None = None) -> bool:
    """Return whether ``base_url/slug`` answers with a 2xx status."""
    client = client or httpx.Client(timeout=5)
    return client.get(f"{base_url.rstrip('/')}/{slug}").is_success
