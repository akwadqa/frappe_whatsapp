import frappe


def execute():
	"""Confirmation templates already used by events keep issuing QR codes, as before."""
	if not frappe.db.has_column("WhatsApp Templates", "requires_qr_code"):
		return
	for template in frappe.get_all(
		"Occasion", filters={"confirmed_template": ["is", "set"]}, pluck="confirmed_template", distinct=True
	):
		frappe.db.set_value("WhatsApp Templates", template, "requires_qr_code", 1, update_modified=False)
