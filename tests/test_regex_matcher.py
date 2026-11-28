from coordinate_extractor.regex_matcher import extract_coordinates


def test_gps():
    result = extract_coordinates("Дональд Трамп, срочно, мы нашли нефть, координаты 59.93428, 30.33510")

    assert ("GPS", "59.93428, 30.33510") in result

def test_no_coordinates():
    result = extract_coordinates("01.01.2001 43.aaaaaa")

    assert result == []
