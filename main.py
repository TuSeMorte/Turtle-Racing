import random
import turtle
from turtle import Turtle, Screen

is_race_on = False
screen = Screen()
screen.setup(500, 400)

userChoice = screen.textinput(title="Choose the winner", prompt="Which turtle will win the race? Choose a color: ")
print(userChoice)
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-235, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

if userChoice:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 220:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == userChoice:
                print(f"You are a winner! The {winning_color} turtle won the race!")
                break
            else:
                print(f"You are not a winner! The {winning_color} turtle won the race!")
                break
        random_distance = random.randint(0,10)
        turtle.forward(random_distance)

screen.exitonclick()

