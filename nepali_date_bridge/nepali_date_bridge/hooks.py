app_name = "nepali_date_bridge"
app_title = "Nepali Date Bridge"
app_publisher = "Ashutosh"
app_description = "Reliable Nepali date conversion bridge for Frappe"
app_email = "contact@dndts.net"
app_license = "MIT"

app_include_css = "nepali_date_bridge.bundle.css"
app_include_js = "nepali_date_bridge.bundle.js"

after_install = ["nepali_date_bridge.setup.create_custom_fields"]
after_migrate = ["nepali_date_bridge.setup.create_custom_fields"]

doctype_js = {
	"Nepali Date Demo": "nepali_date/doctype/nepali_date_demo/nepali_date_demo.js",
	"Nepali Date Demo Child": "nepali_date/doctype/nepali_date_demo_child/nepali_date_demo_child.js",
}

doc_events = {}
extend_bootinfo = "nepali_date_bridge.api.calendar.extend_bootinfo"
