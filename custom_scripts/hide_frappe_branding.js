// Hide Frappe branding - inject this via Website Settings
frappe.ready(() => {
    // Hide "About" menu item
    $(document).on('click', '.dropdown-help, .navbar-help', function(e) {
        $('a[data-action="about"]').hide();
    });
    
    // Hide About on page load
    setTimeout(() => {
        $('a[data-action="about"]').hide();
    }, 500);
    
    // Override About dialog if it opens
    const originalAbout = frappe.ui.toolbar.Toolbar.prototype.make_about;
    if (originalAbout) {
        frappe.ui.toolbar.Toolbar.prototype.make_about = function() {
            frappe.msgprint({
                title: __("About"),
                message: `
                    <div style="text-align: center; padding: 20px;">
                        <h3>Ops Agora</h3>
                        <p>School Management System</p>
                    </div>
                `
            });
        };
    }
    
    // Hide footer branding
    $(".footer-powered").hide();
    
    // Replace Frappe/ERPNext text with Ops Agora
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
