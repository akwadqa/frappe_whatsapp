# Copyright (c) 2025, Shridhar Patil and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Occasion(Document):
	def validate(self):
		self.set_requires_qr_code()

	def set_requires_qr_code(self):
		"""The confirmation template decides whether guests get a QR code ticket."""
		self.requires_qr_code = (
			frappe.db.get_value("WhatsApp Templates", self.confirmed_template, "requires_qr_code") or 0
			if self.confirmed_template
			else 0
		)
