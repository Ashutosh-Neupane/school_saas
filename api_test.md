# Denimnation Ecommerce API Documentation

This document is the definitive technical reference for the Denimnation ecommerce backend APIs.

## 🔗 Base URL
```
http://localhost:8080/api/method/denimnation_ecommerce.api.<method_name>
```

---

## 🏗️ Standard Response Format

Every API returns a consistent JSON structure.

### ✅ Success
```json
{
  "status": "success",
  "message": "Human readable message",
  "data": { ... }
}
```

### ❌ Error
```json
{
  "status": "error",
  "message": "Reason for failure",
  "data": null
}
```

> **Data Cleaning**: All responses automatically strip Frappe internal fields: `owner`, `creation`, `modified`, `docstatus`, `idx`, `parent`, `parenttype`, `parentfield`.

---

## 🔐 1. Authentication

### `sign_up` POST — Guest
| Field | Type | Required |
|---|---|---|
| `email` | String | ✅ |
| `full_name` | String | ✅ |
| `contact` | String | ✅ |
| `password` | String | ✅ |

**Response** _(Testing Only)_:
```json
{ "message": "OTP sent to your email", "otp": "834291", "_dev_note": "OTP returned for testing only" }
```

---

### `verify_otp` POST — Guest
| Field | Type | Required |
|---|---|---|
| `email` | String | ✅ |
| `otp` | String | ✅ |

---

### `login` POST — Guest
| Field | Type | Required |
|---|---|---|
| `usr` | String | ✅ |
| `pwd` | String | ✅ |
| `guest_cart_guid` | String | Optional — merges guest cart on login |

**Response data**: `api_key`, `api_secret`, `full_name`, `email`, `sid`, `cart`

---

### `forgot_password` POST — Guest
| Field | Type | Required |
|---|---|---|
| `email` | String | ✅ |

**Response** _(Testing Only)_: `{ "otp": "123456", "_dev_note": "..." }`

---

### `reset_password` POST — Guest
| Field | Type | Required |
|---|---|---|
| `email` | String | ✅ |
| `otp` | String | ✅ |
| `new_password` | String | ✅ |

---

### `change_password` POST — 🔒 Auth Required
| Field | Type | Required |
|---|---|---|
| `old_password` | String | ✅ |
| `new_password` | String | ✅ |

---

## 👤 2. User Profile

### `get_profile` GET — 🔒 Auth Required
Returns current user's name, email, phone, and loyalty balance.

**Response data**:
```json
{ "email": "user@x.com", "full_name": "Ram Sharma", "phone": "980...", "loyalty_points_balance": 150.0, "customer_id": "CUST-001" }
```

---

### `update_profile` POST — 🔒 Auth Required
| Field | Type | Required |
|---|---|---|
| `full_name` | String | Optional |
| `phone` | String | Optional |

---

### `get_loyalty_balance` GET — 🔒 Auth Required
**Response data**:
```json
{ "balance": 150.0, "value_per_point": 1.0, "currency_equivalent": 150.0 }
```

---

## 🛒 3. Cart

> Pass `guid` for guest sessions. Logged-in users use session cookies.

| Method | Endpoint | Key Params |
|---|---|---|
| POST | `add_to_cart` | `item_code`, `qty`, `guid` |
| GET | `get_cart` | `guid` |
| POST | `update_cart_qty` | `item_code`, `qty`, `guid` |
| POST | `remove_from_cart` | `item_code`, `guid` |

---

## ❤️ 4. Wishlist

| Method | Endpoint | Key Params |
|---|---|---|
| POST | `toggle_wishlist` | `item_code`, `guid` |
| GET | `get_wishlist` | `guid` |

---

## 🛍️ 5. Shop & Products

| Method | Endpoint | Key Params |
|---|---|---|
| GET | `get_products` | `category`, `sort_by`, `page`, `page_size`, `search` |
| GET | `get_product` | `item_code` |
| GET | `get_filters` | — |
| GET | `get_home_highlights` | — |
| GET | `get_you_may_also_like` | `item_code` |
| GET | `search_products` | `query` |

**Sort options**: `newest`, `price_asc`, `price_desc`, `best_seller`, `top_rated`

---

## 💰 6. Checkout & Calculation

### `calculate_cart_totals` POST/GET — Guest OK
| Field | Type | Default |
|---|---|---|
| `coupon` | String | None |
| `delivery_place` | String | None (location_name) |
| `loyalty_points` | Float | 0 |
| `guid` | String | None (for guests) |

**Response data**:
```json
{
  "total": 2000.0,
  "discount_amount": 200.0,
  "loyalty_points_discount": 100.0,
  "loyalty_points_earned_preview": 200.0,
  "grand_total_after_discount": 1700.0,
  "delivery_charge": 100.0,
  "final_total": 1800.0,
  "coupon_message": "Promo Coupon Applied."
}
```

---

## 🗺️ 7. Delivery Locations

Use these to populate Province → City → Location dropdowns in the checkout form.

| Method | Endpoint | Params |
|---|---|---|
| GET | `get_provinces` | — |
| GET | `get_cities` | `province` (optional filter) |
| GET | `get_delivery_locations` | `city` (optional filter) |

**get_delivery_locations** response:
```json
{ "locations": [{ "name": "New Baneshwor", "city": "Kathmandu", "district": "KATHMANDU", "delivery_charge": 100 }] }
```

---

## 📦 8. Orders

### `place_order` POST — 🔒 Auth Required

| Field | Type | Required |
|---|---|---|
| `full_name` | String | ✅ |
| `delivery_location` | String | ✅ (location_name) |
| `delivery_type` | String | ✅ `Door2Door` / `Pickup` / `Express` |
| `payment_method` | String | ✅ `COD` / `eSewa` / `Bank Transfer` |
| `contact` | String | Optional |
| `remark` | String | Optional |
| `reference_code` | String | Required if not COD |
| `cod_value` | Float | Optional |
| `coupon` | String | Optional |
| `loyalty_points` | Float | Optional — points to redeem |

**Response data**: `order_id`, `subtotal`, `coupon_discount`, `loyalty_discount`, `delivery_charge`, `grand_total`, `payment_status`

---

| Method | Endpoint | Params |
|---|---|---|
| GET | `get_orders` | `page`, `page_size` |
| GET | `get_order` | `order_id` |
| POST | `cancel_order` | `order_id` |

---

## ⭐ 9. Reviews

| Method | Endpoint | Params |
|---|---|---|
| POST | `add_review` 🔒 | `item_code`, `rating` (1-5), `comment` |
| GET | `get_reviews` | `item_code`, `page`, `page_size` |

> **Auto-rating**: After every add/update, `avg_rating` and `review_count` are automatically recalculated on the Item.

---

## 📜 10. Legal & FAQ

| Method | Endpoint |
|---|---|
| GET | `get_about_us` |
| GET | `get_privacy_policy` |
| GET | `get_returns_and_exchanges` |
| GET | `get_faqs` |

---

## ⚙️ 11. CMS Config

| Method | Endpoint | Description |
|---|---|---|
| GET | `get_site_config` | Branding, colors, navbar (mega menu), footer, social links |
| GET | `get_homepage_config` | Hero slides, crafted tabs, banner, why-cards, posts |

---

## 📰 12. Newsletter

### `subscribe_newsletter` POST — Guest OK
| Field | Type | Required |
|---|---|---|
| `email` | String | ✅ |

---

## 🏭 13. Back-Office (Staff Only)

| Method | Endpoint | Description |
|---|---|---|
| GET | `get_ecommerce_orders_to_process` | Orders for review modal |
| POST | `create_bulk_ecommerce_picklists` | Bulk Pick List from order_names |
| POST | `create_fulfilment_docs` | Creates DN + SI from pick_list_name |
| GET | `get_generated_docs` | Returns docs generated for a pick list |

---

## 🧪 Quick Test

```bash
BASE="http://localhost:8080/api/method/denimnation_ecommerce.api"

# Sign up (OTP returned in response for testing)
curl -X POST "$BASE.sign_up" -H "Content-Type: application/json" \
  -d '{"email":"dev@test.com","full_name":"Dev User","contact":"9800000000","password":"123456"}'

# Calculate totals with coupon
curl -X POST "$BASE.calculate_cart_totals" -H "Content-Type: application/json" \
  -d '{"coupon":"WELCOME10","delivery_place":"New Baneshwor","guid":"my-guest-guid"}'

# Get delivery locations for a city
curl "$BASE.get_delivery_locations?city=Kathmandu"

# Get provinces
curl "$BASE.get_provinces"
```

## 🚀 Complete API Reference

**Environment Variables:**
`{{baseurl}}` = `http://localhost:8080/api/method/denimnation_ecommerce.api.`

### 🔐 Authentication
* **Sign Up**
  * `POST {{baseurl}}sign_up`
  * Body: `{"email": "", "full_name": "", "contact": "", "password": ""}`
* **Verify OTP**
  * `POST {{baseurl}}verify_otp`
  * Body: `{"email": "", "otp": ""}`
* **Login**
  * `POST {{baseurl}}login`
  * Body: `{"usr": "", "pwd": "", "guest_cart_guid": ""}`
* **Forgot Password**
  * `POST {{baseurl}}forgot_password`
  * Body: `{"email": ""}`
* **Resend OTP**
  * `POST {{baseurl}}resend_otp`
  * Body: `{"email": "", "purpose": "signup|reset_password"}`
* **Reset Password**
  * `POST {{baseurl}}reset_password`
  * Body: `{"email": "", "otp": "", "new_password": ""}`
* **Change Password**
  * `POST {{baseurl}}change_password`
  * Body: `{"old_password": "", "new_password": ""}`

### 👤 User Profile & Loyalty
* **Get Profile**
  * `GET {{baseurl}}get_profile`
* **Update Profile**
  * `POST {{baseurl}}update_profile`
  * Body: `{"full_name": "", "phone": ""}`
* **Get Loyalty Balance**
  * `GET {{baseurl}}get_loyalty_balance`

### 🛒 Cart
* **Get Cart**
  * `GET {{baseurl}}get_cart?guid=`
* **Add To Cart**
  * `POST {{baseurl}}add_to_cart`
  * Body: `{"item_code": "", "qty": 1, "guid": ""}`
* **Update Cart Qty**
  * `POST {{baseurl}}update_cart_qty`
  * Body: `{"item_code": "", "qty": 1, "guid": ""}`
* **Remove From Cart**
  * `POST {{baseurl}}remove_from_cart`
  * Body: `{"item_code": "", "guid": ""}`
* **Clear Cart**
  * `POST {{baseurl}}clear_cart`
  * Body: `{"guid": ""}`

### ❤️ Wishlist
* **Get Wishlist**
  * `GET {{baseurl}}get_wishlist?guid=`
* **Toggle Wishlist**
  * `POST {{baseurl}}toggle_wishlist`
  * Body: `{"item_code": "", "guid": ""}`
* **Remove From Wishlist**
  * `POST {{baseurl}}remove_from_wishlist`
  * Body: `{"item_code": "", "guid": ""}`
* **Clear Wishlist**
  * `POST {{baseurl}}clear_wishlist`
  * Body: `{"guid": ""}`

### 🛍️ Shop & Search
* **Get Filters**
  * `GET {{baseurl}}get_filters`
* **Get Home Highlights**
  * `GET {{baseurl}}get_home_highlights`
* **Get Products**
  * `GET {{baseurl}}get_products?category=&sort_by=newest&page=1&page_size=12&search=`
* **Get Product Details**
  * `GET {{baseurl}}get_product?item_code=`
* **Get You May Also Like**
  * `GET {{baseurl}}get_you_may_also_like?item_code=`
* **Search Products**
  * `GET {{baseurl}}search_products?query=`

### 💰 Checkout & Totals
* **Calculate Cart Totals**
  * `POST {{baseurl}}calculate_cart_totals`
  * Body: `{"coupon": "", "delivery_place": "", "loyalty_points": 0, "guid": ""}`
* **Validate Checkout**
  * `POST {{baseurl}}validate_checkout`
  * Body: `{"delivery_location": "", "delivery_type": "", "payment_method": "", "coupon": "", "guid": ""}`
* **Get Provinces**
  * `GET {{baseurl}}get_provinces`
* **Get Cities**
  * `GET {{baseurl}}get_cities?province=`
* **Get Delivery Locations**
  * `GET {{baseurl}}get_delivery_locations?city=`

### 📦 Orders
* **Place Order**
  * `POST {{baseurl}}place_order`
  * Body: `{"full_name": "", "delivery_location": "", "delivery_type": "Door2Door", "payment_method": "COD", "contact": "", "remark": "", "reference_code": "", "cod_value": 0, "coupon": "", "loyalty_points": 0, "guid": ""}`
* **Get Orders**
  * `GET {{baseurl}}get_orders?page=1&page_size=10`
* **Get Order Details**
  * `GET {{baseurl}}get_order?order_id=`
* **Cancel Order**
  * `POST {{baseurl}}cancel_order`
  * Body: `{"order_id": ""}`

### ⭐ Reviews
* **Get Reviews**
  * `GET {{baseurl}}get_reviews?item_code=&page=1&page_size=10`
* **Add Review**
  * `POST {{baseurl}}add_review`
  * Body: `{"item_code": "", "rating": 5, "comment": ""}`

### ✉️ Contact & Newsletter
* **Submit Contact Message**
  * `POST {{baseurl}}submit_contact_message`
  * Body: `{"full_name": "", "email": "", "message": "", "phone": "", "subject": ""}`
* **Subscribe Newsletter**
  * `POST {{baseurl}}subscribe_newsletter`
  * Body: `{"email": ""}`

### 📜 Legal & CMS Config
* **Get Site Config**
  * `GET {{baseurl}}get_site_config`
* **Get Homepage Config**
  * `GET {{baseurl}}get_homepage_config`
* **Get About Us**
  * `GET {{baseurl}}get_about_us`
* **Get Privacy Policy**
  * `GET {{baseurl}}get_privacy_policy`
* **Get Returns & Exchanges**
  * `GET {{baseurl}}get_returns_and_exchanges`
* **Get FAQs**
  * `GET {{baseurl}}get_faqs`

### 🏭 Fulfillment (Admin)
* **Get Orders to Process**
  * `GET {{baseurl}}get_ecommerce_orders_to_process`
* **Create Bulk Picklists**
  * `POST {{baseurl}}create_bulk_ecommerce_picklists`
  * Body: `{"order_names": ["", ""]}`
* **Create Fulfillment Docs**
  * `POST {{baseurl}}create_fulfilment_docs`
  * Body: `{"pick_list_name": ""}`
* **Get Generated Docs**
  * `GET {{baseurl}}get_generated_docs?pick_list_name=`
* **Trigger Bulk PDF Generation**
  * `POST {{baseurl}}trigger_bulk_pdf_generation`
  * Body: `{"pick_list_name": "", "doctype": ""}`
* **Get Bulk PDF Status**
  * `GET {{baseurl}}get_bulk_pdf_status?pick_list_name=`

