app_name = "whitelabel"
app_title = "Whitelabel"
app_publisher = "Ops Agora"
app_description = "ERPNext v16 Whitelabel"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "info@opsagora.com"
app_license = "MIT"
app_version = "16.0.1"

app_include_css = "/assets/whitelabel/css/whitelabel.css?v=2"
app_include_js = "/assets/whitelabel/js/whitelabel.js?v=2"

web_include_css = "/assets/whitelabel/css/whitelabel_web.css?v=2"

boot_session = "whitelabel.api.boot_session"

after_migrate = ["whitelabel.api.whitelabel_patch"]

override_whitelisted_methods = {
	"frappe.utils.change_log.show_update_popup": "whitelabel.api.ignore_update_popup"
}

fixtures = ["Whitelabel Setting"]
