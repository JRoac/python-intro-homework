try:
    with open("../data/missing.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: File not found. Make sure you have the correct file path!")


