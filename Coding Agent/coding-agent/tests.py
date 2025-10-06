
from functions.run_python_file import run_python_file

def main():
    working_dir ="calculator"
    print(run_python_file("calculator", "main.py" ,["3 + 5"]))


#f __name__ == "__main__":
main()


