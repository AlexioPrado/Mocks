from unittest.mock import Mock
from lab_game import get_random_item, award_badge

def test_get_random_item():
    choice_rng = Mock()
    choice_rng.choice.return_value = "sword"
    result = get_random_item("Aria", choice_rng)
    assert result == "Aria found a sword"

def test_award_badge():
    mock_logger = Mock()
    award_badge("Aria", "Angels of Delusion", mock_logger)
    mock_logger.log.assert_called_once_with("Aria earned Angels of Delusion")