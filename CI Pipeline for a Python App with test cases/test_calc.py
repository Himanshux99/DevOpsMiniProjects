from calc import add,subs
def test_add():
	assert add(4,5) == 9
	assert add(4,1) == 5
def test_subs():
	assert subs(5,4) == 1
	assert subs(6,8) == -2
