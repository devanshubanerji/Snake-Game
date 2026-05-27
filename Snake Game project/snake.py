from turtle import Turtle
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
Up = 90
Down = 270
Left = 180
Right = 0

class Snake:

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for positions in STARTING_POSITIONS:
            new_turtle = Turtle("circle")
            new_turtle.color("black")
            new_turtle.penup()
            new_turtle.goto(positions)
            self.segments.append(new_turtle)
    def move(self):
        for t in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[t - 1].xcor()
            new_y = self.segments[t - 1].ycor()
            self.segments[t].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)
  

    

    def up(self):
        if self.head.heading() !=  Down:
             self.head.setheading(Up)
    def down(self):
        if self.head.heading() != Up:
             self.head.setheading(Down)
    def left(self):
        if self.head.heading() != Right:
            self.head.setheading(Left)
    def right(self):
        if self.head.heading() != Left:
            self.head.setheading(Right)
    def extend(self):
        # Add a new segment at the last segment's position
        self.add_segment(self.segments[-1].position())

    def add_segment(self, position):
        new_turtle = Turtle("circle")
        new_turtle.color("black")
        new_turtle.penup()
        new_turtle.goto(position)
        self.segments.append(new_turtle)
    


        