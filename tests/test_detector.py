from models.treasure_detector import detect_treasure

def test_detect_treasure():
    result = detect_treasure('fake_image.png')
    assert result['found']
