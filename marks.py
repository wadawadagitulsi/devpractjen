import sys

def calculate(marks):
    total = sum(marks)
    percentage = total / 5

    if all(m >= 35 for m in marks):
        result = "Pass"
    else:
        result = "Fail"

  

    return total, percentage, result

if __name__ == "__main__":
    name = sys.argv[1]
    marks = [int(x) for x in sys.argv[2:7]]

    total, percentage, result= calculate(marks)

    print("Name:", name)
    print("Total:", total)
    print("Percentage:", percentage)

    print("Result:", result)