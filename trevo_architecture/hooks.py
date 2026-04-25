app_name = "trevo_architecture"
app_title = "Trevo Architecture"
app_publisher = "Ashutosh"
app_description = "Architecture governance, source inventory, and extraction planning for Trevo"
app_email = "contact@dndts.net"
app_license = "mit"
app_home = "/app/trevo-app-domain"

add_to_apps_screen = [
	{
		"name": app_name,
		"logo": "/assets/frappe/images/frappe-framework-logo.svg",
		"title": app_title,
		"route": app_home,
	}
]

after_install = "trevo_architecture.install.after_install"
after_migrate = ["trevo_architecture.install.after_migrate"]
