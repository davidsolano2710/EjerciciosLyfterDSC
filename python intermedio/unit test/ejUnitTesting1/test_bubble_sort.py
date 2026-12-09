import pytest
import burbuja


def test_bubble_sort_works_small_list():
    # Arrange
    input_list = [2, 1]
    
    # Act
    burbuja.bubble_sort(input_list)

    # Assert
    assert input_list == [1, 2]


def test_bubble_sort_works_big_list():
    # Arrange
    input_list = numeros = [166, 486, 78, 203, 334, 25, 38, 421, 275, 49, 188, 299, 30, 466, 260,
           110, 20, 45, 223, 215, 36, 124, 47, 283, 218, 31, 424, 290, 64, 115,
           323, 322, 489, 32, 296, 300, 204, 26, 114, 24, 286, 440, 69, 149, 481,
           74, 277, 61, 293, 158, 287, 418, 350, 93, 53, 298, 452, 328, 97, 191,
           50, 281, 365, 33, 289, 475, 317, 106, 255, 349, 273, 219, 398, 161, 239,
           465, 233, 186, 154, 128, 407, 447, 358, 400, 125, 42, 295, 422, 269, 254,
           176, 374, 230, 148, 312, 494, 453, 263, 456, 85, 388, 410, 498, 251, 216,
           21, 343, 40, 392, 460, 294, 427, 175, 356, 180, 305, 432, 297, 234, 480]
    
    # Act
    burbuja.bubble_sort(input_list)

    # Assert
    assert input_list == [20, 21, 24, 25, 26, 30, 31, 32, 33, 36, 38, 40, 42, 45, 47,
                     49, 50, 53, 61, 64, 69, 74, 78, 85, 93, 97, 106, 110, 114, 115,
                     124, 125, 128, 148, 149, 154, 158, 161, 166, 175, 176, 180, 186, 188, 191,
                     203, 204, 215, 216, 218, 219, 223, 230, 233, 234, 239, 251, 254, 255, 260,
                     263, 269, 273, 275, 277, 281, 283, 286, 287, 289, 290, 293, 294, 295, 296,
                     297, 298, 299, 300, 305, 312, 317, 322, 323, 328, 334, 343, 349, 350, 356,
                     358, 365, 374, 388, 392, 398, 400, 407, 410, 418, 421, 422, 424, 427, 432,
                     440, 447, 452, 453, 456, 460, 465, 466, 475, 480, 481, 486, 489, 494, 498]


def test_bubble_sort_works_empty_list():
    # Arrange
    input_list = []
    
    # Act
    burbuja.bubble_sort(input_list)

    # Assert
    assert input_list == []


def test_bubble_sort_doesnt_work_diff_parameters():
    # Arrange
    input_list = (3,2,1)
    
    # Act Assert
    with pytest.raises(ValueError):
        burbuja.bubble_sort(input_list)

