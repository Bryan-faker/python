import  pytest
@pytest.mark.parametrize("name,word", [["anqila","I love anqila"],["qiao","I love qiao"]])
def test_name(name, word):
    print(f'{name} word is {word}')