import pytest
from functions import add_list

def test_add_list_small_list():
    # Arrange
    input_list = [1, 2]
    # Act
    result = add_list(input_list)
    # Assert
    assert result == 3


def test_add_list_big_list():
    # Arrange
    input_list = [166, 486, 78, 203, 334, 25, 38, 421, 275, 49, 188, 299,
                    30, 466, 260, 110, 20, 45, 223, 215, 36, 124, 47, 283,
                    218, 31, 424, 290, 64, 486, 115, 323, 322, 299, 486, 32,
                    296, 300, 204, 26, 500, 114, 24, 286, 440, 69, 149, 215,
                    74, 277, 61, 293, 158, 287, 418, 350, 93, 53, 298, 293,
                    328, 97, 191, 50, 281, 365, 33, 289, 31, 317, 106, 255,
                    349, 273, 219, 398, 161, 239, 300, 473, 233, 186, 154, 128,
                    407, 93, 358, 400, 125, 42, 295, 154, 269, 254, 449, 176,
                    374, 230, 148, 312, 38, 61, 263, 215, 85, 388, 176, 78,
                    478, 251, 216, 21, 493, 343, 40, 392, 286, 294, 405, 449]
    
    # Act
    result = add_list(input_list)

    # Assert
    assert result == 27303


def test_add_list_empty_list():
    # Arrange
    input_list = []
    
    # Act
    result = add_list(input_list)

    # Assert
    assert result == 0
