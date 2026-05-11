import frappe
from nepali_date_bridge.core.bridge import ad_to_bs

def sync_nepali_date(doc, method=None):
	"""
	Universal sync handler for major doctypes to keep 'nepali_date' updated.
	This is called before save.
	"""
	# Priority list of date fields to sync from
	date_fields = ["posting_date", "transaction_date", "date"]
	
	source_field = None
	for df in date_fields:
		if hasattr(doc, df):
			source_field = df
			break
			
	if not source_field or not hasattr(doc, "nepali_date"):
		return
		
	ad_date = doc.get(source_field)
	if ad_date:
		try:
			doc.nepali_date = ad_to_bs(ad_date)
		except Exception as e:
			# Silently fail if conversion logic isn't ready or input is invalid
			# This prevents blocking document save
			pass
