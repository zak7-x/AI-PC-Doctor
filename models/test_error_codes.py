
from diagnosis.error_codes import find_error_code


print("==============================")
print(" WINDOWS ERROR CODE TEST")
print("==============================")

code = input("\nEnter Windows error code: ")

result = find_error_code(code)

print("\nSEARCH RESULT")
print("------------------------------")
print(result)
