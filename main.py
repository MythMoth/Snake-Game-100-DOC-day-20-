from turtle import Screen, Turtle
import time
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Snake")

class Segment:
    def __init__(self, position):
        self.position = position
        self.segment = Turtle("square")
        self.segment.hideturtle()
        self.segment.penup()
        self.segment.color("green")
        self.segment.goto(position)


class Snake:
    def __init__(self):
        self.segment_positions = [(0,0), (0,-20), (0,-40)]
        self.segments = [Segment(position) for position in self.segment_positions]
        self.head = self.segments[0]
        self.direction_amounts = {"N": (0, 20), "S": (0, -20), "E": (20, 0), "W": (-20, 0)}
        self.direction = "N"
        self.food_position, self.food = self.new_food()
        self.move_lock = False

    def move(self):
        change = self.direction_amounts[self.direction]
        new_position = (self.head.position[0] + change[0], self.head.position[1] + change[1])

        new_segment = Segment(new_position)
        new_segment.segment.showturtle()
        self.segments.insert(0, new_segment)
        self.head = self.segments[0]

        self.segment_positions.insert(0, new_position)

        self.segments[-1].segment.hideturtle()
        self.segments.pop()
        self.segment_positions.pop()

        self.move_lock = False

    def turn_left(self):
        if self.direction != "E" and not self.move_lock:
            self.direction = "W"
            self.move_lock = True

    def turn_right(self):
        if self.direction != "W" and not self.move_lock:
            self.direction = "E"
            self.move_lock = True

    def turn_up(self):
        if self.direction != "S" and not self.move_lock:
            self.direction = "N"
            self.move_lock = True

    def turn_down(self):
        if self.direction != "N" and not self.move_lock:
            self.direction = "S"
            self.move_lock = True

    def is_lost(self):
        if (self.head.position[0] >= 300 or self.head.position[0] <= -300 or self.head.position[1] >= 300
        or self.head.position[1] <= -300):
            return True
        elif self.head.position in self.segment_positions[1:]:
            return True
        else:
            return False

    def add_segment(self):
        new_position = self.segment_positions[-1]
        self.segments.append(Segment(new_position))
        self.segment_positions.append(new_position)

    def new_food(self):
        x_location = (random.randint(0,28) - 14) * 20
        y_location = (random.randint(0, 28) - 14) * 20

        location = (x_location, y_location)

        food = Turtle("square")
        food.penup()
        food.color("red")
        food.goto(location)

        return location, food

    def is_food(self):
        if self.food_position == self.head.position:
            self.food.hideturtle()
            self.food.clear()
            del self.food
            self.add_segment()
            self.food_position, self.food = self.new_food()
            return True
        else:
            return False

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("black")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Courier", 24, "bold"))

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Courier", 36, "bold"))

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

snake = Snake()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.turn_up, "Up")
screen.onkey(snake.turn_down, "Down")
screen.onkey(snake.turn_right, "Right")
screen.onkey(snake.turn_left, "Left")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.2)
    snake.move()
    if snake.is_food():
        scoreboard.increase_score()

    if snake.is_lost():
        game_is_on = False
        scoreboard.game_over()

screen.exitonclick()