import pytest
from functions import string_word_sorter

def test_string_word_works_with_numbers():
    #Arrange
    input_string = "python-variable-funcion-computadora-monitor-alacran-123"
    #Act
    result = string_word_sorter(input_string)
    #Assert
    assert result == "123-alacran-computadora-funcion-monitor-python-variable"


def test_string_word_works_with_special_characters():
    #Arrange
    input_string = "python-variable-funcion-computadora-monitor-alacran-@"
    #Act
    result = string_word_sorter(input_string)
    #Assert
    assert result == "@-alacran-computadora-funcion-monitor-python-variable"


def test_string_word_works_with_empty_string():
    #Arrange
    input_string = ""
    #Act
    result = string_word_sorter(input_string)
    #Assert
    assert result == ""