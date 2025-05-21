import pytest
from src.cli import main

def test_bad_exits(capsys):
    with pytest.raises(SystemExit):
        main(["add", "Mon", "--ex", "oops"])  # wrong format
