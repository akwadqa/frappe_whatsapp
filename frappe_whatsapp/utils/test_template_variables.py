import datetime
import unittest

from frappe_whatsapp.utils.template_variables import formatted_value, is_formatted_field


class TestTemplateVariables(unittest.TestCase):
	doc = {"date": datetime.date(2026, 12, 18), "time": datetime.timedelta(hours=16), "empty": None}

	def value(self, field_name, language_code="ar"):
		return formatted_value(self.doc, field_name, language_code)

	def test_arabic(self):
		self.assertEqual(self.value("date:day"), "الجمعة")
		self.assertEqual(self.value("date:long"), "18 ديسمبر")
		self.assertEqual(self.value("time:12h"), "4 مساءً")

	def test_english(self):
		self.assertEqual(self.value("date:day", "en"), "Friday")
		self.assertEqual(self.value("date:long", "en_US"), "18 December")
		self.assertEqual(self.value("time:12h", "en"), "4 PM")

	def test_time_minutes_morning_noon_midnight(self):
		self.assertEqual(formatted_value({"t": "09:30:00"}, "t:12h", "ar"), "9:30 صباحاً")
		self.assertEqual(formatted_value({"t": "12:00:00"}, "t:12h", "en"), "12 PM")
		self.assertEqual(formatted_value({"t": "00:15:00"}, "t:12h", "en"), "12:15 AM")

	def test_date_as_string(self):
		self.assertEqual(formatted_value({"d": "2026-12-16"}, "d:day", "ar"), "الأربعاء")

	def test_empty_and_unknown(self):
		self.assertIsNone(self.value("empty:day"))
		with self.assertRaises(ValueError):
			self.value("date:weird")

	def test_is_formatted_field(self):
		self.assertTrue(is_formatted_field("date:day"))
		self.assertFalse(is_formatted_field("date"))
