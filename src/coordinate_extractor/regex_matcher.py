import re

"""Вспомогательные регулярки"""
DECIMAL_COORD = r'\d{1,3}\.\d+'
DOUBLE_DIGIT = r'\d\d'
REGEX_GPS_MIN_SEC_SINGLE = rf'({DOUBLE_DIGIT}°{DOUBLE_DIGIT}\'{DOUBLE_DIGIT}(\.\d+)?\")'
FLOAT_NUMBER = r'(\d+(\.\d+)?)'
HEIGHT=rf'({FLOAT_NUMBER}\s*[МмMm])'
MGRS_ZONE = r'[C-HJ-NP-X]'
MGRS_SQUARE = r'[A-HJ-NP-Z][A-HJ-NP-V]'
MGRS_DIGITS = r'\d{10}|\d{8}|\d{6}|\d{4}|\d{2}'
MGRS_DIGITS_SPACE = r'\d\s+\d|\d{2}\s+\d{2}|\d{3}\s+\d{3}|\d{4}\s+\d{4}|\d{5}\s+\d{5}'


"""Десятичные GPS-координаты"""
REGEX_GPS = rf'({DECIMAL_COORD}(\s*,\s*|\s+){DECIMAL_COORD})'

"""GPS-координаты в формате градус-минута-секунда"""
REGEX_GPS_MIN_SEC = rf'({REGEX_GPS_MIN_SEC_SINGLE}[NS]\s+{REGEX_GPS_MIN_SEC_SINGLE}[EW])'

"""Координаты в формате СК-42 (проекция на плоскость)"""
REGEX_SURFACE = rf'(X:\s*{FLOAT_NUMBER}\s*Y:\s*{FLOAT_NUMBER})'

"""Координаты в формате ГСК-2011"""
REGEX_GSK_2011 = rf'({REGEX_GPS_MIN_SEC_SINGLE}\s+с\.ш\.\s+{REGEX_GPS_MIN_SEC_SINGLE}\s+в\.д\.\s+{HEIGHT})'
REGEX_GSK_2011_XYZ = rf'({REGEX_SURFACE}\s+Z:{FLOAT_NUMBER})'

"""Координаты в формате MGRS"""
REGEX_MGRS = rf'({MGRS_ZONE}\s*{MGRS_SQUARE}\s*({MGRS_DIGITS}|{MGRS_DIGITS_SPACE}))\b'

regex_dict = {
    "GPS": REGEX_GPS,
    "GPS_MIN_SEC": REGEX_GPS_MIN_SEC,
    "SURFACE CK 42": REGEX_SURFACE,
    "GSK 2011": REGEX_GSK_2011,
    "GSK 2011 XYZ": REGEX_GSK_2011_XYZ,
    "MGRS": REGEX_MGRS
}

"""Регулярным выражением находит координаты в заданной строке"""
def extract_coordinates(data: str) -> list[tuple[str, str]]:
    cords = []
    for type, pattern in regex_dict.items():
        res = re.finditer(pattern, data)

        for r in res:
            cords.append((type, r.group(0)))

    return cords


