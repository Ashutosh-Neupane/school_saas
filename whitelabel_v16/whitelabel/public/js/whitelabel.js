$(document).ready(function() {
	setTimeout(function() {
		$('.dropdown-help').remove();
		$('.navbar-help').remove();
		$('[data-action="about"]').closest('li').remove();
		$('.app-publisher').hide();
		$('.app-name').hide();
		$('.module-category').hide();
		
		function hideAndReplace() {
			$('.dropdown-help').remove();
			$('.navbar-help').remove();
			$('[data-action="about"]').closest('li').remove();
			$('.app-publisher').hide();
			$('.app-name').hide();
			$('.module-category').hide();
			
			$('body').find('*').contents().each(function() {
				if (this.nodeType === 3 && this.textContent.trim()) {
					this.textContent = this.textContent
						.replace(/Frappe/g, 'Ops Agora')
						.replace(/frappe/g, 'Ops Agora')
						.replace(/ERPNext/g, 'Ops Agora')
						.replace(/erpnext/g, 'Ops Agora');
				}
			});
		}
		
		hideAndReplace();
		setInterval(hideAndReplace, 2000);
	}, 500);
});
