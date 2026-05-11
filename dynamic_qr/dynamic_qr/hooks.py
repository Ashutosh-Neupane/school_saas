app_name = "dynamic_qr"
app_title = "Dynamic QR"
app_publisher = "Ashutosh Neupane"
app_description = "Fonepay QR Integration"
app_email = "[emailid]"
app_license = "mit"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/dynamic_qr/css/dynamic_qr.css"
app_include_js = "/assets/dynamic_qr/js/fonepay_pos.js"

# include js, css files in header of web template
# web_include_css = "/assets/dynamic_qr/css/dynamic_qr.css"
# web_include_js = "/assets/dynamic_qr/js/dynamic_qr.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "dynamic_qr/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
page_js = {"point-of-sale" : "public/js/fonepay_pos.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "dynamic_qr.utils.jinja_methods",
# 	"filters": "dynamic_qr.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "dynamic_qr.install.before_install"
# after_install = "dynamic_qr.install.after_install"

# Uninstallation
# --------------

# before_uninstall = "dynamic_qr.uninstall.before_uninstall"
# after_uninstall = "dynamic_qr.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To setup dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "dynamic_qr.utils.before_app_install"
# after_app_install = "dynamic_qr.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "dynamic_qr.utils.before_app_uninstall"
# after_app_uninstall = "dynamic_qr.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "dynamic_qr.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in Python
# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"dynamic_qr.tasks.all"
# 	],
# 	"daily": [
# 		"dynamic_qr.tasks.daily"
# 	],
# 	"hourly": [
# 		"dynamic_qr.tasks.hourly"
# 	],
# 	"weekly": [
# 		"dynamic_qr.tasks.weekly"
# 	],
# 	"monthly": [
# 		"dynamic_qr.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "dynamic_qr.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "dynamic_qr.event.get_events"
# }
#
# each method should contain ("customer": "system_field") lock
fixtured_doctypes = [
	{"doctype": "Property Setter", "filters": [["module", "=", "Dynamic QR"]]},
	{"doctype": "Custom Field", "filters": [["dt", "=", "Sales Invoice"], ["fieldname", "=", "fonepay_trace_id"]]},
]

# Python extracts from JS
# -----------------------

# auth_hooks = [
# 	"dynamic_qr.auth.validate"
# ]

# Website route repository fix
# ----------------------------

# website_route_rules = [{"from_route": "/dynamic_qr/<path:app_path>", "to_route": "dynamic_qr"},]
