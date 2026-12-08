import pytest
from functions import lower_upper_counter


def test_lower_upper_counter_small_string():
    #Arrange
    input_string = "Aa"
    #Act
    result = lower_upper_counter(input_string)
    #Assert
    assert result == (1,1)


def test_lower_upper_counter_doesnt_count_numbers():
    #Arrange
    input_string = "Aa123"
    #Act
    result = lower_upper_counter(input_string)
    #Assert
    assert result == (1,1)


def test_lower_upper_counter_doesnt_count_special_characters():
    #Arrange
    input_string = "Aa!@#"
    #Act
    result = lower_upper_counter(input_string)
    #Assert
    assert result == (1,1)



