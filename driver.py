#Kaitlyn Bedgood KU ID 3190399
#Due 4/28/2025

from executive import Executive

def main():
  input_file = input("Enter the name of the input file: ")
  my_exec = Executive(input_file)
  my_exec.read_file()

if __name__ == "__main__":
  main()