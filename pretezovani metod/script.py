from complex_number import ComplexNumber as CN
import re

def replace_i(expression):
    expression = re.sub(r"(\d+(\.\d+)?)i", r"CN(0,\1)", expression)
    expression = re.sub(r"\bi\b", r"CN(0,1)", expression)
    return expression


expression = "(1 - i) * 3.1 + (3i - 2) / 4"

result = eval(replace_i(expression), {
    "CN": CN,
    "__builtins__": {}
})

print(result)