__author__ = "9078084, Aljajeh"
# Made with no ai <3

from epr_03_course_pages_module import openCourseWindow
from epr_03_dec_to_base_calc_module import decimalToBasis
from epr_03_turtle_module import chaosTurtle, InputChaosTurtle

def endProgram():
     print("ending program")
     return

def welcomePrinting() :
        print("Welcome! You can:")
        print("enter c for opening a dersired course's page")
        print("enter d for converting a decimal to a desired base")
        print("enter t for drawing using chaos trutle")
        print("enter e for program end")

def runMainProgram() :
     """"The central logic of the program"""
     isFunctionEnded = False
     welcomePrinting()
     userInput = input("input: ").lower()
     while userInput != "c" and userInput != "d" and userInput != "t" and userInput != "e":
           print("invalid input, program restarted:")
           welcomePrinting()
           userInput = input("input: ").lower()
     match(userInput):
          case("c"):
               isFunctionEnded = openCourseWindow()
          case("d"):
               converted = decimalToBasis()
               if converted:
                    print(converted)
                    isFunctionEnded = True
          case("t"):
               n, x, y = InputChaosTurtle()
               chaosTurtle(n, (x, y))
               isFunctionEnded = True
          case("e"):
               endProgram()

     if isFunctionEnded:
          runMainProgram()


# testers + main program

if __name__ == "__main__":
    runMainProgram()