app_name = "nepali_date_bridge"
app_title = "Nepali Date Bridge"
app_publisher = "Ashutosh"
app_description = "Reliable Nepali date conversion bridge for Frappe"
app_email = "contact@dndts.net"
app_license = "MIT"

app_include_css = "/assets/nepali_date_bridge/css/nepali.datepicker.css"
app_include_js = [
	"/assets/nepali_date_bridge/js/nepali.datepicker.js",
	"/assets/nepali_date_bridge/js/nepali_calendar.js",
]

after_install = ["nepali_date_bridge.setup.create_custom_fields"]
after_migrate = ["nepali_date_bridge.setup.create_custom_fields"]

doctype_js = {
	"Nepali Date Demo": "nepali_date/doctype/nepali_date_demo/nepali_date_demo.js",
	"Nepali Date Demo Child": "nepali_date/doctype/nepali_date_demo_child/nepali_date_demo_child.js",
	"Ecommerce Settings": "public/js/ecommerce_settings.js",
}
