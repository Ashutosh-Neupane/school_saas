import frappe
import re

def apply_custom_branding():
    """Apply custom branding to hide Frappe references"""
    
    # Custom JS to hide About and Help menus + replace text
    custom_js = """
frappe.ready(() => {
    setTimeout(() => {
        $('a[data-action="about"]').hide();
        $('.dropdown-help').hide();
    }, 500);
    
    if (frappe.ui.toolbar && frappe.ui.toolbar.Toolbar) {
        frappe.ui.toolbar.Toolbar.prototype.make_about = function() {
            frappe.msgprint({
                title: __("About"),
                message: '<div style="text-align:center;padding:20px;"><h3>Ops Agora</h3><p>School Management System</p></div>'
            });
        };
    }
    
    $(".footer-powered").hide();
    
    // Replace any visible Frappe/ERPNext text
    function replaceText() {
        $('body *').contents().filter(function() {
            return this.nodeType === 3;
        }).each(function() {
            this.textContent = this.textContent.replace(/frappe/gi, 'Ops Agora').replace(/erpnext/gi, 'Ops Agora');
        });
    }
    
    replaceText();
    setInterval(replaceText, 2000);
});
"""
    
    # Custom CSS
    custom_css = """
.dropdown-help, .mobile-help, a[data-action="about"], .footer-powered { display: none !important; }
footer a[href*="frappe.io"], footer a[href*="erpnext.com"] { display: none !important; }
"""
    
    # Update Website Settings
    frappe.db.set_value("Website Settings", "Website Settings", "custom_html_head", f"<style>{custom_css}</style>")
    frappe.db.set_value("Website Settings", "Website Settings", "custom_html_body", f"<script>{custom_js}</script>")
    
    frappe.db.commit()
    frappe.clear_cache()
    
    print("Custom branding applied successfully!")

if __name__ == "__main__":
    apply_custom_branding()
