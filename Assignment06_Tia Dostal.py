# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   TDostal,11/22/2026,Created Script
# ------------------------------------------------------------------------------------------ #
import json
from textwrap import indent

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# Define the Data Constants
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Program's Data
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

#student_first_name: str = ''  # Holds the first name of a student entered by the user.
#student_last_name: str = ''  # Holds the last name of a student entered by the user.
#course_name: str = ''  # Holds the name of a course entered by the user.
#student_data: dict = {}  # one row of student data
#file = None  # Holds a reference to an opened file.

# Processing -------------------------------------------------------------#

class FileProcessor:
    """
    A collection of processing layer functions that work with JSON files

    ChangeLog: (who, when, what)
    TDostal, 11/22/2026, Created Class
    """
    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """
        This function reads data from a file

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        file = None

        try:
            file = open(file_name, "r")
            student_data = json.load(file)
        except FileNotFoundError as e:
            IO.output_error_message("Text file must exist before running this script!", e)
        except Exception as e:
            IO.output_error_message("There was a non-specific error!", e)
        finally:
            if file is not None and file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        This function writes data to a file

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        file = None

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent= 2)
        except TypeError as e:
            IO.output_error_message("Please check that the data is a valid JSON format", e)
        except Exception as e:
            IO.output_error_message("There was a non-specific error!", e)
        finally:
            if file is not None and file.closed == False:
                file.close()

# Presentation -------------------------------------------------------------#
class IO:
    """
    A collection of presentation layer function that manage user input and output

    ChangeLog: (who, when, what)
    TDostal, 11/22/2026, Created Class
    """
    @staticmethod
    def output_error_message(message:str, error: Exception = None):
        """
        This function displays a custom error message to the user

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        print(message, end = "\n\n")
        if error is not None:
            print("-- Technical Error Message --")
            print(error, error.__doc__, type(error), sep = '\n')

    @staticmethod
    def output_menu(menu: str):
        """
        This function displays the menu of choices to the user

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        print() #Adds extra space to make it look nicer
        print(menu)
        print() #Adds extra space to make it look nicer

    @staticmethod
    def input_menu_choice():
        """
        This function gets user input for menu selection

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: string with the users choice
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1", "2", "3", "4"): #strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_message(e.__str__()) #Not passing the exception object to avoid the technical message

        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """
        This function present the user with current data

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        print()
        print("-" * 50)
        for student in students:
            print(f'{student["FirstName"]}, {student["LastName"]}, {student["CourseName"]}')
        print("-" * 50)
        print()

    @staticmethod
    def input_student_data(student_data: list):
        """
        This function gets the first name, last name, and course from the user

        ChangeLog: (Who, When, What)
        TDostal, 11/22/2026, Created function
        :return: None
        """
        try:
            #input the data
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            course_name = input("Please enter the name of the course: ")

            student_data = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            students.append(student_data)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")

        except ValueError as e:
            IO.output_error_message("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_message("There was a non-specific error!", e)
        return student_data

#End of function definitions

#Beginning of the main body of this script
students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

#Repeat the following tasks
while True:
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()

    if menu_choice == "1": #Input user data
        IO.input_student_data(student_data=students)
        continue

    elif menu_choice == "2": #Display current data
        IO.output_student_courses(student_data=students)
        continue

    elif menu_choice == "3": #Save data in a file
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        print("Data Saved!")
        print("The following data was written to the file:")
        print(json.dumps(students, indent= 2))
        continue

    elif menu_choice == "4": #End the program
        print("Program Ended")
        break #out of the while loop





