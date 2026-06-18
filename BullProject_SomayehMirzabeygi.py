import tkinter as tk
import time
import math
import random

colors = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan", "brown"]

def calculate_distance(x_bullet, y_bullet, x_enemy, y_enemy):
    x_dist = (x_bullet - x_enemy) ** 2
    y_dist = (y_bullet - y_enemy) ** 2
    return math.sqrt(x_dist + y_dist)

def handle_input(event):
   
    key = event.char.lower()
    
    if key == "f":
        
        bullet_1 = Bullet(ball_1.x1, ball_1.y1 - ball_1.r)
        bullet_list.append(bullet_1)
    elif key in ["w", "a", "s", "d"]:
        ball_1.update(key)


def focus_canvas(event):
    canvas.focus_set()

class Ball():
    def __init__(self, x, y, r, color):
        self.x1 = x
        self.y1 = y
        self.r = r
        self.color = color
        
    def draw(self, canvas):
        canvas.create_oval(self.x1 - self.r, self.y1 - self.r, self.x1 + self.r, self.y1 + self.r, fill=self.color)
        
    def update(self, char):
        if char == "a" and self.x1 - self.r > 0:       # چپ
            self.x1 -= 20
        elif char == "d" and self.x1 + self.r < 600:   # راست
            self.x1 += 20
        elif char == "w" and self.y1 - self.r > 0:     # بالا
            self.y1 -= 20
        elif char == "s" and self.y1 + self.r < 500:   # پایین
            self.y1 += 20

class Bullet():
    def __init__(self, x1, y1):
        self.x1 = x1
        self.y1 = y1
        self.r = 5
        self.color = "orange"
        
    def draw(self, canvas):
        canvas.create_oval(self.x1 - self.r, self.y1 - self.r, self.x1 + self.r, self.y1 + self.r, fill=self.color)
        
    def update(self):
        self.y1 -= 25  

class Enemy():
    def __init__(self, x, y, r):
        self.x1 = x
        self.y1 = y
        self.r = r
        self.color = random.choice(colors)
        self.vy = 4  
        
    def draw(self, canvas):
        canvas.create_oval(self.x1 - self.r, self.y1 - self.r, self.x1 + self.r, self.y1 + self.r, fill=self.color)
        
    def update(self):
        self.y1 += self.vy


root = tk.Tk()
root.geometry("800x600")
root.title("MY Ball Game")


canvas = tk.Canvas(root, bg="light blue", width=600, height=500)
canvas.pack(pady=20)


canvas.bind("<KeyPress>", handle_input)

canvas.bind("<Button-1>", focus_canvas)

bullet_list = list()
enemy_list = list()

ball_1 = Ball(300, 450, 20, "red")
last_enemy_time = time.time()

def game_loop():
    global last_enemy_time
    canvas.delete("all")
    
    
    if time.time() - last_enemy_time > 1.5:
        enemy_list.append(Enemy(random.randint(40, 560), 0, 20))
        last_enemy_time = time.time()
        
    ball_1.draw(canvas)
    
    
    for bullet in bullet_list[:]:
        bullet.update()
        bullet.draw(canvas)
        if bullet.y1 < 0:
            bullet_list.remove(bullet)
            
  
    for enemy in enemy_list[:]:
        enemy.update()
        enemy.draw(canvas)
        
       
        for bullet in bullet_list[:]:
            if calculate_distance(bullet.x1, bullet.y1, enemy.x1, enemy.y1) <= (bullet.r + enemy.r):
                if enemy in enemy_list: enemy_list.remove(enemy)
                if bullet in bullet_list: bullet_list.remove(bullet)
                break
                
      
        if calculate_distance(ball_1.x1, ball_1.y1, enemy.x1, enemy.y1) <= (ball_1.r + enemy.r):
            canvas.create_text(300, 250, text="GAME OVER", fill="red", font=("Helvetica", 35, "bold"))
            return 
            
        if enemy.y1 > 500:
            enemy_list.remove(enemy)
            
    root.after(30, game_loop)


canvas.focus_force()

game_loop()
root.mainloop()