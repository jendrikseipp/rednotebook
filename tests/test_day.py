from rednotebook.data import Day, Month


def test_to_string():
    year_number = 2000
    month_number = 10
    day_number = 15
    month = Month(year_number, month_number)
    day = Day(month, day_number)

    str_version = f"{year_number}-{month_number}-{day_number:02d}"
    assert str(day) == str_version


def test_string_day_keys():
    month = Month(2026, 7, {"1": {"text": "hello"}})
    assert list(month.days) == [1]
    assert month.get_day(1).text == "hello"


def test_hashtags():
    month = Month(2000, 10)
    day = Day(month, 20)
    assert day.hashtags == []
    day.text = "#tag"
    assert day.hashtags == ["tag"]
    day.text = "abc #tag"
    assert day.hashtags == ["tag"]
    day.text = "abc #tag_with_longer_name"
    assert day.hashtags == ["tag_with_longer_name"]
    day.text = "abc #tag def"
    assert day.hashtags == ["tag"]


def test_hashtags_follow_text_changes():
    day = Day(Month(2000, 10), 20, {"text": "#old"})
    assert day.hashtags == ["old"]
    day.replace_all("#old", "#new")
    assert day.hashtags == ["new"]
    day.content = {"text": "#other", "category": None}
    assert day.hashtags == ["other"]
    assert day.categories == ["category", "other"]
    day.text = ""
    assert day.hashtags == []
