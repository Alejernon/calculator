from calculator import add, subtract, multiply, divide, CircleArea
from batch_calculator import process_calculation

def test_add():
	assert add(2, 3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_subract():
	assert subtract(5, 3) == 2

def test_multiply():
	assert multiply(4, 3) == 12

def test_AC():
	assert add(6, "AC") == "RESET"

def test_divide_uneven():
	# Arrange
	a, b = 5, 2
	# Act
	result = divide(a, b)
	# Assert
	assert result == 2.5

def test_negative():
	assert process_calculation("add","2","-3") == ("OK", -1.0, "")

def test_decimals():
	assert process_calculation("multiply","2.5","4") == ("OK", 10.0, "")

def test_white_space():
	assert process_calculation(" add "," 2" ," 3 ") == ("OK", 5.0, "")

def test_unknown_operation():
	assert process_calculation("%", "5", "8") == \
		("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
	assert process_calculation("add", "hi", "3") == \
		("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
	assert process_calculation("divide", "10", "0") == \
		("ERROR", "", "DIVISION_BY_ZERO")



def test_circleArea():
	assert CircleArea(-4) == "Error"
