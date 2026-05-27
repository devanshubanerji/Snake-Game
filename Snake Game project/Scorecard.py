from turtle import Turtle

class Scorecard(Turtle):
     def __init__(self):
          super().__init__()
          self.score = 0
          self.color("black")
          self.penup()
          self.goto(0,270)
          self.update_scorecard()
          self.hideturtle()
     
     def game_over(self):
          self.clear()
          self.goto(0,0)
          self.write(f"GAME OVER", align= "center", font=("Arial", 16, "bold"))
     

     def increase_scorecard(self):
          self.score += 1
          self.update_scorecard()
     
     def update_scorecard(self):
          self.clear()
          self.write(f"Score {self.score}", align= "center", font=("Arial", 16, "normal"))


     
     
          
          