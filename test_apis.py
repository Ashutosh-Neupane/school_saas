#!/usr/bin/env python3
"""Denimnation Ecommerce - Full API Test Suite. Run: python3 test_apis.py"""
import requests, json, sys, subprocess

BASE = "http://localhost:8080"
PASS, FAIL = "✅", "❌"
results = []


def db(sql):
    r = subprocess.run(
        ["docker", "exec", "school_saas-db-1",
         "mysql", "-uroot", "-padmin", "_773cc5f5b35c4364", "-sNe", sql],
        capture_output=True, text=True,
    )
    return r.stdout.strip()


def test(name, resp, check=None):
    try:
        data = resp.json()
    except Exception:
        data = {}
    exc = data.get("exc") or data.get("exception")
    ok = True
    if exc and check is None:
        ok = False
    elif check:
        try:
            ok = bool(check(data, resp))
        except Exception as e:
            ok = False
    symbol = PASS if ok else FAIL
    print(f"{symbol} {name}")
    if not ok:
        body = json.dumps(data)[:250]
        print(f"   → {body}")
    results.append((name, ok))
    return data


# ── Cleanup ──────────────────────────────────────────────────────────────────
def cleanup():
    db("DELETE FROM `tabPending Verification User` WHERE email='apitest@denimnation.com';")
    db("DELETE FROM `tabUser` WHERE email='apitest@denimnation.com';")
    db("DELETE FROM `tabCart`;")
    db("DELETE FROM `tabWishlist`;")
    db("DELETE FROM `tabReview` WHERE user='apitest@denimnation.com';")
    db("UPDATE `tabItem` SET show_in_website=1, is_best_seller=1, is_new_arrival=1 WHERE name='SKU001';")
    db("UPDATE `tabItem` SET show_in_website=1, is_best_seller=0, is_new_arrival=0 WHERE name='SKU002';")
    db("UPDATE `tabItem` SET show_in_website=0 WHERE name='SKU003';")

cleanup()

print("\n" + "=" * 55)
print("  DENIMNATION ECOMMERCE — API TEST SUITE")
print("=" * 55)

session = requests.Session()

# ── AUTH ─────────────────────────────────────────────────────────────────────
print("\n── AUTH ──────────────────────────────────────────────")

PWD = "Denim$ecure2024"

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.sign_up",
    data={"email": "apitest@denimnation.com", "full_name": "API Test",
          "contact": "9800000001", "password": PWD})
test("sign_up creates pending user", r,
     lambda d, _: "message" in d and "exc" not in d)

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.sign_up",
    data={"email": "apitest@denimnation.com", "full_name": "API Test",
          "contact": "9800000001", "password": PWD})
test("sign_up duplicate resends OTP without error", r,
     lambda d, _: "exc" not in d)

otp = db("SELECT otp FROM `tabPending Verification User` WHERE email='apitest@denimnation.com' LIMIT 1;")
print(f"   OTP: {otp}")

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.verify_otp",
    data={"email": "apitest@denimnation.com", "otp": "000000"})
test("verify_otp wrong OTP → error", r,
     lambda d, resp: resp.status_code >= 400 or "exc" in d)

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.verify_otp",
    data={"email": "apitest@denimnation.com", "otp": otp})
test("verify_otp correct OTP creates user", r,
     lambda d, resp: resp.status_code == 200 and "exc" not in d)

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.login",
    data={"usr": "apitest@denimnation.com", "pwd": "wrongpassword"})
test("login wrong password → error", r,
     lambda d, resp: resp.status_code >= 400 or "exc" in d)

# Build a guest cart to test merge on login
guest = requests.Session()
rg = guest.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_to_cart",
    data={"item_code": "SKU001", "qty": "2"})
guest_guid = (rg.json().get("message") or {}).get("guid", "") if rg.ok else ""
print(f"   Guest GUID: {guest_guid}")

# Use a fresh session for login (signup session has stale state)
login_session = requests.Session()
r = login_session.post(f"{BASE}/api/method/denimnation_ecommerce.api.login",
    data={"usr": "apitest@denimnation.com", "pwd": PWD,
          "guest_cart_guid": guest_guid})
test("login correct credentials → api_key returned", r,
     lambda d, _: isinstance(d.get("message"), dict) and "api_key" in d["message"])

msg = r.json().get("message") or {}
if not isinstance(msg, dict):
    msg = {}
api_key = msg.get("api_key", "")
api_secret = msg.get("api_secret", "")
print(f"   api_key: {api_key[:12]}..." if api_key else "   api_key: (missing)")

if guest_guid:
    test("login merges guest cart → cart in response", r,
         lambda d, _: len((d.get("message") or {}).get("cart", {}).get("item_table", [])) > 0)

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.forgot_password",
    data={"email": "apitest@denimnation.com"})
test("forgot_password known email → OK", r,
     lambda d, _: "exc" not in d)

r = session.post(f"{BASE}/api/method/denimnation_ecommerce.api.forgot_password",
    data={"email": "nobody@nowhere.com"})
test("forgot_password unknown email → error", r,
     lambda d, resp: resp.status_code >= 400 or "exc" in d)

# ── SHOP ─────────────────────────────────────────────────────────────────────
print("\n── SHOP ──────────────────────────────────────────────")

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_filters")
test("get_filters → categories + sort_options", r,
     lambda d, _: "categories" in (d.get("message") or {}) and "sort_options" in (d.get("message") or {}))

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_products")
test("get_products → items list with total", r,
     lambda d, _: "items" in (d.get("message") or {}) and "total" in (d.get("message") or {}))

items = (r.json().get("message") or {}).get("items", [])
test("get_products excludes show_in_website=0 (SKU003 hidden)", r,
     lambda d, _: not any(i.get("name") == "SKU003" for i in items))

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_products?search=SKU001")
test("get_products search=SKU001 → at least 1 result", r,
     lambda d, _: len((d.get("message") or {}).get("items", [])) >= 1)

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_home_highlights")
test("get_home_highlights → best_sellers/new_arrivals/trending/top_rated", r,
     lambda d, _: all(k in (d.get("message") or {}) for k in
                      ["best_sellers", "new_arrivals", "trending", "top_rated"]))

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_you_may_also_like?item_code=SKU001")
test("get_you_may_also_like → list", r,
     lambda d, _: isinstance(d.get("message"), list))

# ── CART ─────────────────────────────────────────────────────────────────────
print("\n── CART ──────────────────────────────────────────────")

anon = requests.Session()

r = anon.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_to_cart",
    data={"item_code": "SKU001", "qty": "3"})
test("add_to_cart guest → guid generated", r,
     lambda d, _: (d.get("message") or {}).get("guid") is not None)
guid = (r.json().get("message") or {}).get("guid", "")

r = anon.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_to_cart",
    data={"item_code": "SKU001", "qty": "2", "guid": guid})
items_t = (r.json().get("message") or {}).get("cart", {}).get("item_table", [])
test("add_to_cart same item accumulates qty (3+2=5)", r,
     lambda d, _: any(i.get("qty") == 5.0 for i in
                      (d.get("message") or {}).get("cart", {}).get("item_table", [])))

r = anon.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_to_cart",
    data={"item_code": "SKU002", "qty": "1", "guid": guid})
test("add_to_cart second item → 2 items in cart", r,
     lambda d, _: len((d.get("message") or {}).get("cart", {}).get("item_table", [])) == 2)

r = anon.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_cart?guid={guid}")
row = ((r.json().get("message") or {}).get("cart", {}).get("item_table") or [{}])[0]
test("get_cart → enriched items (item_name, rate, image)", r,
     lambda d, _: "item_name" in row)

r = anon.post(f"{BASE}/api/method/denimnation_ecommerce.api.update_cart_qty",
    data={"item_code": "SKU001", "qty": "10", "guid": guid})
test("update_cart_qty → qty becomes 10", r,
     lambda d, _: any(i.get("qty") == 10.0 for i in
                      (d.get("message") or {}).get("cart", {}).get("item_table", [])))

r = anon.post(f"{BASE}/api/method/denimnation_ecommerce.api.remove_from_cart",
    data={"item_code": "SKU001", "guid": guid})
test("remove_from_cart → SKU001 gone", r,
     lambda d, _: all(i.get("item_code") != "SKU001" for i in
                      (d.get("message") or {}).get("cart", {}).get("item_table", [])))

r = anon.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_cart")
test("get_cart no guid → new guid returned", r,
     lambda d, _: (d.get("message") or {}).get("guid") is not None)

# ── WISHLIST ─────────────────────────────────────────────────────────────────
print("\n── WISHLIST ──────────────────────────────────────────")

wl = requests.Session()

r = wl.post(f"{BASE}/api/method/denimnation_ecommerce.api.toggle_wishlist",
    data={"item_code": "SKU001"})
test("toggle_wishlist add → 1 item, guid returned", r,
     lambda d, _: len((d.get("message") or {}).get("wishlist", {}).get("items", [])) == 1)
wguid = (r.json().get("message") or {}).get("guid", "")

r = wl.post(f"{BASE}/api/method/denimnation_ecommerce.api.toggle_wishlist",
    data={"item_code": "SKU002", "guid": wguid})
test("toggle_wishlist add second → 2 items", r,
     lambda d, _: len((d.get("message") or {}).get("wishlist", {}).get("items", [])) == 2)

r = wl.post(f"{BASE}/api/method/denimnation_ecommerce.api.toggle_wishlist",
    data={"item_code": "SKU001", "guid": wguid})
test("toggle_wishlist remove SKU001 → 1 item left", r,
     lambda d, _: len((d.get("message") or {}).get("wishlist", {}).get("items", [])) == 1)

r = wl.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_wishlist?guid={wguid}")
row = ((r.json().get("message") or {}).get("wishlist", {}).get("items") or [{}])[0]
test("get_wishlist → enriched items (item_name, rate)", r,
     lambda d, _: "item_name" in row)

r = wl.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_wishlist")
test("get_wishlist no guid → new guid", r,
     lambda d, _: (d.get("message") or {}).get("guid") is not None)

# ── LEGAL & FAQ ───────────────────────────────────────────────────────────────
print("\n── LEGAL & FAQ ───────────────────────────────────────")

for ep, label in [("get_about_us", "About Us"),
                  ("get_privacy_policy", "Privacy Policy"),
                  ("get_returns_and_exchanges", "Returns & Exchanges")]:
    r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.{ep}")
    test(f"{label} → title + content", r,
         lambda d, _: "title" in (d.get("message") or {}))

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_faqs")
test("get_faqs → list", r,
     lambda d, _: isinstance(d.get("message"), list))

# ── REVIEWS ───────────────────────────────────────────────────────────────────
print("\n── REVIEWS ───────────────────────────────────────────")

# Login as the test user in a fresh session for review tests
review_session = requests.Session()
rl = review_session.post(f"{BASE}/api/method/login",
    data={"usr": "apitest@denimnation.com", "pwd": PWD})
# Fetch CSRF token required for authenticated POST
csrf = review_session.get(f"{BASE}/api/method/frappe.auth.get_logged_user").headers.get("X-Frappe-CSRF-Token", "")
review_headers = {"X-Frappe-CSRF-Token": csrf}

r = review_session.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_review",
    data={"item_code": "SKU001", "rating": "5", "comment": "Great jeans!"},
    headers=review_headers)
test("add_review authenticated → name returned", r,
     lambda d, _: "name" in (d.get("message") or {}))

r = review_session.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_review",
    data={"item_code": "SKU001", "rating": "4", "comment": "Updated"},
    headers=review_headers)
test("add_review again → updates existing review", r,
     lambda d, _: "name" in (d.get("message") or {}))

r = session.get(f"{BASE}/api/method/denimnation_ecommerce.api.get_reviews?item_code=SKU001")
test("get_reviews → reviews list + total", r,
     lambda d, _: "reviews" in (d.get("message") or {}) and "total" in (d.get("message") or {}))

r = requests.post(f"{BASE}/api/method/denimnation_ecommerce.api.add_review",
    data={"item_code": "SKU001", "rating": "5"})
test("add_review unauthenticated → 401/403", r,
     lambda d, resp: resp.status_code in (401, 403) or "exc" in d)

# ── SUMMARY ───────────────────────────────────────────────────────────────────
print("\n" + "=" * 55)
passed = sum(1 for _, ok in results if ok)
failed = sum(1 for _, ok in results if not ok)
print(f"  RESULTS: {passed} passed  {failed} failed  ({len(results)} total)")
if failed:
    print("\n  FAILED:")
    for name, ok in results:
        if not ok:
            print(f"    {FAIL} {name}")
print("=" * 55 + "\n")
sys.exit(0 if failed == 0 else 1)
