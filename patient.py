#Kaitlyn Bedgood KU ID 3190399
#Due 4/28/2025

class Patient:
    """
    Represents a patient and their information. Severity is used to compare
    patients, if patients have same severity, age is used for comparison, if 
    age is the same, we will use pt_count 
    """

    def __init__(self, first_name, last_name, age, illness, severity, pt_count):
        self.first_name = first_name
        self.last_name = last_name
        self.age = int(age)
        self.illness = illness
        self.severity = int(severity)
        self.pt_count = int(pt_count) #order of arrival

    def __lt__(self, other):
        if self.severity != other.severity:
            return self.severity < other.severity
        if self.age != other.age:
            return self.age < other.age
        return self.pt_count > other.pt_count
    
    def __gt__(self, other):
        if self.severity != other.severity:
            return self.severity > other.severity
        if self.age != other.age:
            return self.age > other.age
        return self.pt_count > other.pt_count

    def __eq__(self, other):
        return (self.severity == other.severity and self.age == other.age and self.pt_count == other.pt_count) 

    def __ne__(self, other):
        return not self.__eq__(other) 
    
    def __str__(self):
        return f"\tName: {self.last_name}, {self.first_name}\n\tAge: {self.age}\n\tSuffers from: {self.illness}\n\tIllness severiy: {self.severity}\n\tArrival order: {self.pt_count}"