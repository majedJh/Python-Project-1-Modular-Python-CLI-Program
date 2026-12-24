__author__ = "9078084, Aljajeh"
# Made with no ai <3

import webbrowser

def openCourseWindow ():
    """Reads course shortcut from user, opens it in new window of default browser, returns true when fully excuted """
    
    print("your enrolled courses at the moment: EPR, STO, DisMod, EMS")
    course = input("enter the desired course: ").lower()

    while course != "epr" and course != "sto" and course != "dismod" and course != "ems":
        print("invalid input, please try again")
        print("your enrolled courses at the moment: EPR, STO, DisMod, EMS")
        course = input("enter the desired course: ").lower()

    match(course):
        case("epr"):
            webbrowser.open_new_tab("https://moodle.studiumdigitale.uni-frankfurt.de/moodle/course/view.php?id=9240")
        case("sto"):
            webbrowser.open_new_tab("https://moodle.studiumdigitale.uni-frankfurt.de/moodle/course/view.php?id=9342")
        case("dismod"):
            webbrowser.open_new_tab("https://moodle.studiumdigitale.uni-frankfurt.de/moodle/course/view.php?id=399698")
        case("ems"):
            webbrowser.open_new_tab("https://moodle.studiumdigitale.uni-frankfurt.de/moodle/course/view.php?id=9682")
        case _:
            raise Exception("nonvalid module course")

    print("function excuted succesfully, back to the main program :)")
    return True

# Testers

if __name__ == "__main__":
    openCourseWindow()