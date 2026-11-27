from marks import calculate

def test_pass():
    assert calculate([80, 70, 60, 90, 85])[2] == "Pass"

def test_fail():
    assert calculate([80, 30, 60, 90, 85])[2] == "Fail"