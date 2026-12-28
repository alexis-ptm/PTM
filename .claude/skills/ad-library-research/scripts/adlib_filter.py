"""
Direct-response filter for Ad Library rows (the output of adlib_playwright.flatten).

Sorts each ad into one bucket and says why:
  qualifying    lead CTA that goes to an instant form or a landing page
  call_message  phone, Messenger or WhatsApp ads. Not qualifying, but listed
                separately because their promises still count as claimed
  excluded      everything else

Brand blurbs and holiday posts need judgment, so whoever reads the results
removes those. This only catches what can be told from the ad's own fields.
"""
import re
from urllib.parse import urlparse

DEFAULT_CTAS = ("Learn More", "Get Quote", "See Details")
CALL_MESSAGE = re.compile(r"\bcall\b|message|whatsapp|messenger", re.I)
HIRING = re.compile(r"\b(we'?re hiring|we are hiring|now hiring|join our (team|crew)|"
                    r"job opening|apply for (this|the) (job|position))\b", re.I)
MESSAGE_HOSTS = ("wa.me", "whatsapp.com", "m.me", "messenger.com")
SOCIAL_HOSTS = ("facebook.com", "instagram.com")


def on_host(host, domains):
    return any(host == d or host.endswith("." + d) for d in domains)


def signal(days):
    days = days or 0
    if days >= 500:
        return "500+ proven long-running winner"
    if days >= 180:
        return "180+ very strong signal"
    if days >= 90:
        return "90+ strong signal"
    return None


def classify(ad, keep_ctas=DEFAULT_CTAS):
    """-> (bucket, destination, reason)"""
    cta = (ad.get("cta_text") or "").strip()
    cta_type = (ad.get("cta_type") or "").replace("_", " ")
    link = (ad.get("link_url") or "").strip()
    text = (ad.get("body_text") or "").replace("\u2019", "'")
    if link and "://" not in link and not link.startswith("tel:"):
        link = "https://" + link
    url = urlparse(link)
    host = (url.hostname or "").lower()

    if HIRING.search(text):
        return "excluded", None, "hiring ad"
    if (CALL_MESSAGE.search(cta) or CALL_MESSAGE.search(cta_type)
            or url.scheme == "tel" or on_host(host, MESSAGE_HOSTS)):
        return "call_message", None, f"call or message ad ({cta or cta_type or link})"
    if "{{" in text:
        return "excluded", None, "catalog ad"
    if cta.lower() not in {c.lower() for c in keep_ctas}:
        return "excluded", None, f"CTA not on the list ({cta or 'none'})"
    if not host:
        return "excluded", None, "no link"
    if on_host(host, ("fb.me",)):
        return "qualifying", "instant form", None
    if on_host(host, SOCIAL_HOSTS):
        return "excluded", None, "links to a social page"
    return "qualifying", "landing page", None


def annotate(ad, keep_ctas=DEFAULT_CTAS):
    bucket, destination, reason = classify(ad, keep_ctas)
    return {**ad, "bucket": bucket, "destination": destination,
            "filter_reason": reason, "signal": signal(ad.get("days_running"))}


def library_link(page_id):
    if not page_id:
        return None
    return ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all"
            f"&country=US&media_type=all&search_type=page&view_all_page_id={page_id}")


def by_competitor(ads):
    """Facts for the competitor log, one entry per page. Takes annotated ads."""
    pages = {}
    for ad in ads:
        if ad["bucket"] == "excluded":
            continue
        key = str(ad.get("page_id") or ad.get("page_name"))
        page = pages.setdefault(key, {
            "competitor": ad.get("page_name"),
            "library_link": library_link(ad.get("page_id")),
            "qualifying_ads": 0, "longest_days": 0, "signal": None,
            "destinations": {}, "call_message_ads": 0})
        if ad["bucket"] == "call_message":
            page["call_message_ads"] += 1
            continue
        page["qualifying_ads"] += 1
        page["longest_days"] = max(page["longest_days"], ad.get("days_running") or 0)
        page["signal"] = signal(page["longest_days"])
        dest = ad["destination"]
        page["destinations"][dest] = page["destinations"].get(dest, 0) + 1
    return sorted(pages.values(), key=lambda p: p["longest_days"], reverse=True)
