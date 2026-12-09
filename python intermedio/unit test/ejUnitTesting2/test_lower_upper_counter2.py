import pytest
from functions import lower_upper_counter2

def test_lower_upper_counter2_doesnt_count_numbers():
    #Arrange
    input_string = "Aa123"
    #Act
    result = lower_upper_counter2(input_string)
    #Assert
    assert result == (1,1)


def test_lower_upper_counter2_doesnt_work_with_different_types():
    #Arrange
    input_string = 1234
    #Act Assert
    with pytest.raises(ValueError):
        lower_upper_counter2(input_string)



def test_lower_upper_counter2_works_with_big_strings():
    #Arrange
    input_string = "The Quick Brown Fox Jumps Over The Lazy " \
    "Dog While The Sun Sets Behind The Mountains Of COSTA RICA. " \
    "Python Is A Powerful Programming Language Used By Millions Of " \
    "DEVELOPERS Around The World To Build Websites, Analyze Data, " \
    "And Automate Boring Tasks. Learning To Code Takes Time, Patience," \
    " And A LOT Of Practice, But It Is Worth Every Single Minute."

    #Act
    result = lower_upper_counter2(input_string)
    #Assert
    assert result == (78,202)