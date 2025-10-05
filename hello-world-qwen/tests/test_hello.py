import sys
from io import StringIO
from unittest.mock import patch
from hello import colorful_hello_world, main


def test_colorful_hello_world():
    """Test the colorful_hello_world function."""
    # Capture stdout to check the output without actually printing
    captured_output = StringIO()

    # Since the function uses rich.Console() and print functions,
    # we're mainly testing that it runs without error
    try:
        colorful_hello_world()
        # If no exception occurred, the test passes
        assert True
    except Exception:
        assert False, "colorful_hello_world function raised an exception"


def test_main_with_mocked_input():
    """Test the main function with mocked input."""
    # Capture stdout to check the output
    captured_output = StringIO()

    # Mock the input function to return a predefined name
    with patch("hello.input", return_value="TestUser"):
        # Redirect stdout to capture the output
        sys.stdout = captured_output

        # Call the main function
        main()

        # Restore stdout
        sys.stdout = sys.__stdout__

        # Get the output
        output = captured_output.getvalue()

        # Check that the output contains expected elements
        assert "Hello, World!" in output
        assert "TestUser" in output
        assert "Nice to meet you" in output


def test_main_with_empty_input():
    """Test the main function with empty input."""
    captured_output = StringIO()

    # Mock the input function to return an empty string
    with patch("hello.input", return_value=""):
        # Redirect stdout to capture the output
        sys.stdout = captured_output

        # Call the main function
        main()

        # Restore stdout
        sys.stdout = sys.__stdout__

        # Get the output
        output = captured_output.getvalue()

        # Check that the output contains expected elements but no name
        assert "Hello, World!" in output
        assert "Nice to meet you!" in output
        # When input is empty, the greeting should be exactly "Nice to meet you!"
