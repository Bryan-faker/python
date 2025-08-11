import pytest
# @pytest.mark.parametrize("Key", ["value"])
# def test_parametrize(Key):
#     print("test_parametrize" + Key)
@pytest.mark.parametrize("name", ["anqila", "qiao"])
def test_name(name: str):
    print("I am" + name)
