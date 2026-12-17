"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    operation = operation.strip()
    a_text = a_text.strip()
    b_text = b_text.strip()

    if ((operation != "add") and (operation != "subtract") and (operation != "multiply") and (operation != "divide")):
        return("ERROR","","UNKNOWN_OPERATION")
    try:
        float(a_text)
        float(b_text)
    except ValueError:
        return("ERROR","", "INVALID_NUMBER")

    a_text_float = float(a_text)
    b_text_float = float(b_text)

    if((operation == "divide") and (b_text_float == 0)):
        return("ERROR","","DIVISION_BY_ZERO")
    else:
        if (operation == "add"):
            numeric_result = add(a_text_float, b_text_float)
        elif (operation == "subtract"):
            numeric_result = subtract(a_text_float, b_text_float)
        elif (operation == "multiply"):
            numeric_result = multiply(a_text_float, b_text_float)
        elif (operation == "divide"):
            numeric_result = divide(a_text_float, b_text_float)
        if (numeric_result.is_integer()):
            numeric_result = int(numeric_result)
        return("OK",numeric_result,"")
 #   raise NotImplementedError("Complete process_calculation for the coursework")
