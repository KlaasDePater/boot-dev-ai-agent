from functions.get_file_content import get_file_content

lorem = get_file_content("calculator", "lorem.txt")
lorem_length = len(lorem)
print(f"Lorem length: {lorem_length}")
print(f"Last 100 chars of lorem:\n {lorem[-100:]}\n")

main = get_file_content("calculator", "main.py")
print(f"Main.py:\n{main}\n")

calculator = get_file_content("calculator", "pkg/calculator.py")
print(f"Calculator.py:\n{calculator}\n")

bin_cat = get_file_content("calculator", "/bin/cat")
print(bin_cat)

does_not_exist = get_file_content("calculator", "pkg/does_not_exist.py")
print(does_not_exist)