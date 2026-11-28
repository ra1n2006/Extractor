import re

"""Вспомогательные регулярки"""
DECIMAL_COORD = r'\d{1,3}\.\d+'
DOUBLE_DIGIT = r'\d\d'
REGEX_GPS_MIN_SEC_SINGLE = rf'({DOUBLE_DIGIT}°{DOUBLE_DIGIT}\'{DOUBLE_DIGIT}(\.\d+)?\")'
FLOAT_NUMBER = r'(\d+(\.\d+)?)'
HEIGHT=rf'({FLOAT_NUMBER}\s*[МмMm])'

"""Десятичные GPS-координаты"""
REGEX_GPS = rf'({DECIMAL_COORD}(\s*,\s*|\s+){DECIMAL_COORD})'

"""GPS-координаты в формате градус-минута-секунда"""
REGEX_GPS_MIN_SEC = rf'({REGEX_GPS_MIN_SEC_SINGLE}[NS]\s+{REGEX_GPS_MIN_SEC_SINGLE}[EW])'

"""Координаты в формате СК-42 (проекция на плоскость)"""
REGEX_SURFACE = rf'(X:\s*{FLOAT_NUMBER}\s*Y:\s*{FLOAT_NUMBER})'

"""Координаты в формате ГСК-2011"""
REGEX_GSK_2011 = rf'({REGEX_GPS_MIN_SEC_SINGLE}\s+с\.ш\.\s+{REGEX_GPS_MIN_SEC_SINGLE}\s+в\.д\.\s+{HEIGHT})'
REGEX_GSK_2011_SURFACE = rf'({REGEX_SURFACE}\s+Z:{FLOAT_NUMBER})'

"""Координаты в формате MGRS"""
REGEX_MGRS = r'(\d{1,2}[C-HJ-NP-X]\s*[A-HJ-NP-Z][A-HJ-NP-V]\s*(\d{10}|\d{8}|\d{6}|\d{4}|\d{2}))\b'

regex_list=[REGEX_GPS, REGEX_GPS_MIN_SEC, REGEX_SURFACE, REGEX_GSK_2011, REGEX_GSK_2011_SURFACE, REGEX_MGRS]

def extract_coordinates(data: str) -> list[str]:
    cords = []
    for regex in regex_list:
        res = re.finditer(regex, data)

        for r in res:
            cords.append(r.group(0))

    return cords


