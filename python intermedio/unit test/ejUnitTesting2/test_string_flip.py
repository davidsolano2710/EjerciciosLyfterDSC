import pytest
from functions import string_flip

def test_string_flip_small_string():

    # Arrange
    input_string = "he"
    
    # Act
    result = string_flip(input_string)
    
    # Assert
    assert result == "eh"


def test_string_flip_works_with_numbers():

    # Arrange
    input_string = "1234"
    
    # Act
    result = string_flip(input_string)
    
    # Assert
    assert result == "4321"

def test_string_flip():

    # Arrange
    input_string = "hello world! pilf gnirts"
    
    # Act
    result = string_flip(input_string)
    
    # Assert
    assert result == "string flip !dlrow olleh"


def test_string_flip_doesnt_work_with_different_types():

    # Arrange
    input_string = 1234
    
    # Act Assert
    with pytest.raises(ValueError):
        string_flip(input_string)