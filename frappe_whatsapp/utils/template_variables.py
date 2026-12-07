"""Readable date and time values for template variables.

A template's Field Names entry can add a format to a Date or Time field with a colon:

    date:day   -> the weekday name        الجمعة / Friday
    date:long  -> day and month name      18 ديسمبر / 18 December
    time:12h   -> 12-hour time            4 مساءً / 4:30 PM

The text is Arabic when the template's language code starts with "ar", English otherwise.
A plain field name (no colon) is not handled here and keeps Frappe's formatted value.
"""

from frappe.utils import get_time, getdate

AR_DAYS = ("الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد")
EN_DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
AR_MONTHS = (
	"يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
	"يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
)
EN_MONTHS = (
	"January", "February", "March", "April", "May", "June",
	"July", "August", "September", "October", "November", "December",
)
AR_AM, AR_PM = "صباحاً", "مساءً"
EN_AM, EN_PM = "AM", "PM"


def _day(value, arabic):
	weekday = getdate(value).weekday()
	return (AR_DAYS if arabic else EN_DAYS)[weekday]


def _long_date(value, arabic):
	date = getdate(value)
	return f"{date.day} {(AR_MONTHS if arabic else EN_MONTHS)[date.month - 1]}"


def _time_12h(value, arabic):
	time = get_time(value)
	hour = time.hour % 12 or 12
	clock = f"{hour}:{time.minute:02d}" if time.minute else str(hour)
	if arabic:
		return f"{clock} {AR_AM if time.hour < 12 else AR_PM}"
	return f"{clock} {EN_AM if time.hour < 12 else EN_PM}"


FORMATS = {"day": _day, "long": _long_date, "12h": _time_12h}


def is_formatted_field(field_name):
	return ":" in field_name


def formatted_value(doc, field_name, language_code):
	"""Value of a "field:format" entry, or None when the field is empty.
	Raises ValueError for an unknown format."""
	fieldname, fmt = (part.strip() for part in field_name.split(":", 1))
	formatter = FORMATS.get(fmt)
	if not formatter:
		raise ValueError(fmt)
	value = doc.get(fieldname)
	if value in (None, ""):
		return None
	return formatter(value, (language_code or "").lower().startswith("ar"))
