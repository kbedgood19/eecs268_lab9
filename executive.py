#Kaitlyn Bedgood KU ID 3190399
#Due 4/28/2025

from patient import Patient
from maxheap import Maxheap

class Executive:

    """
    Reads in a file and manages patients depending on file input
    """
    def __init__(self, input_file):
        self.input_file = input_file
        self.max_heap = Maxheap()
        self.patient_num = 0

    def read_file(self):
        """
        Reads in file and checks for commands:

        ARRIVE: creates a patient object and adds it to the heap
        COUNT: Shows the number of patients waiting
        NEXT: Shows the next patient in line, next patient is decided by severity and then by age
        TREAT: Removes the next patient from the heap
        """
        with open(self.input_file, "r") as file:
            
            text_file = file.readlines()
            for line in text_file:
                text_line = line.strip("\n").split()

                if len(text_line) == 0: #skips over blank lines and continues reading text file
                    continue
            
                elif text_line[0].upper() == "ARRIVE":
                    self.patient_num +=1
                    patient_info = Patient(text_line[1], text_line[2], text_line[3], text_line[4], text_line[5], self.patient_num)
                    self.max_heap.add(patient_info)
                    
                    
                elif text_line[0].upper() == "COUNT":
                    if self.patient_num > 1:
                        print(f"There are {self.patient_num} patients waiting.\n")
                    elif self.patient_num == 0:
                        print("There are no patients waiting.")
                    else:
                        print(f"There is {self.patient_num} patient waiting.\n")
                   
                elif text_line[0].upper() == "NEXT":
                    try:
                        print(f"Next patient:\n{self.max_heap.peek()}\n")
                    except IndexError:
                        print("There are no more patients.")

                elif text_line[0].upper() == "TREAT":
                    try:
                        self.max_heap.remove_root()
                        self.patient_num -= 1
                    except IndexError:
                        print("There are no more patients.")

                else:
                    print("Not a valid option") 
