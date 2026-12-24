__author__ = "9078084, Aljajeh"
# Made with no ai <3

import turtle
import random

def InputChaosTurtle():
    """takes n, x, y inputs from user, validates them then returns them"""
    
    x = input("enter the inital x: ")
    while not x.isdigit():
        print("invalid input, please try again")
        x = input("enter the inital x: ")

    y = input("enter the inital y: ")
    while not y.isdigit():
        print("invalid input, please try again")
        y = input("enter the inital y: ")

    n = input("enter the num of iterations: ")
    while not n.isdigit():
        print("invalid input, please try again")
        n = input("enter the num of iterations: ")

    return int(n), int(x), int(y)



def chaosTurtle (n, startPoint):
    """ draws a chaos triangle"""

    point1 = (-100, 0)
    point2 = (0, 50)
    point3 = (40, 10)
    points = (point1, point2, point3)

    pen = turtle.Turtle()
    pen.penup()  # To avoid drawing lines

    currentX, currentY = startPoint
    pen.goto(currentX, currentY)

    # run game
    for _ in range(n):
        targetXPoint, targetYPoibt = random.choice(points)

        # calulate midpoint between current position and chosen point
        currentX = (currentX + targetXPoint) / 2
        currentY = (currentY + targetYPoibt) / 2

        pen.goto(currentX, currentY)
        pen.dot(10)

if __name__ == "__main__":
    chaosTurtle(15, (0 ,0))

    # Keep the window open after the excution finishes and returns None
    # only line with AI
    turtle.Screen().exitonclick()