#   a123_apple_1.py
import turtle as trtl
import random
score_writer = trtl.Turtle()
apple = trtl.Turtle()
#-----setup-----
 # Store the file name of your shape
wn = trtl.Screen()
score = 0

score_writer.penup()
score_writer.goto(250,250)
score_writer.pendown()
font_setup = ("Arial", 50, "normal")
letter = trtl.Turtle()
letter.speed(0)
message = trtl.Turtle()



 # Make the screen aware of the new file
      

APPLE_IMAGE = "apple.gif"          
BACKGROUND_IMAGE = "background.gif"
wn.addshape(APPLE_IMAGE)

letter_list = list("abcdefghijklmnopqrstuvwxyz")
current_letter = ""               



# set up the screen
wn.setup(width=1.0, height=1.0)
wn.bgpic(BACKGROUND_IMAGE)
wn.addshape(APPLE_IMAGE)

apple.penup()
apple.hideturtle()



def generate_random_letter():
    global current_letter, letter_list
    
    if len(letter_list)==0:
        
        return ""
        

        

    else:
        number_of_letters = len(letter_list)
        slot = random.randint(0,number_of_letters-1)
        current_letter=letter_list.pop(slot)
        print(current_letter)
        #genarATE RANDOM LETTER
        return current_letter

def get_random_xy():
    x = random.randint(-250,250)
    y = random.randint(75,175)
    return (x,y)
    


def draw_apple_and_letter():
    global current_letter
    letter.clear()          # erase old letter
    apple.shape(APPLE_IMAGE)
    apple.showturtle()

    current_letter = generate_random_letter()
    print(current_letter)
    if current_letter=="":
        score_writer.penup()
        score_writer.goto(-50,0)
        score_writer.pendown()
        
        score_writer.write("You Win!", font=font_setup)
        apple.hideturtle()
        
        return
    

    location = get_random_xy()
    apple.penup()
    apple.goto(location[0], location[1])
    letter.penup()
    letter.goto(location[0]-20, location[1]-45)
    letter.pendown()
    apple.pendown()
    letter.write(current_letter,font=("Ariel", 60, "bold"))
    
    
    return
    



    
def drop_apple():
  global apple
  xcoord = apple.xcor()
  ycoord = apple.ycor()
  apple.penup()
  apple.goto(xcoord, ycoord-250)
  apple.pendown()
  apple.clear()
  apple.hideturtle()
  draw_apple_and_letter()


# ------------- key handling -------------

def handle_key(letter_pressed):
    global current_letter
    # Compare the key pressed to the letter on the apple
    print(letter_pressed, current_letter)
    if letter_pressed == current_letter:
        drop_apple()
    else:
        global score
        score+=1
        score_writer.clear()
        score_writer.write(score, font=font_setup)





# individual key functions 
def press_a():
    handle_key("a")

def press_b():
    handle_key("b")

def press_c():
    handle_key("c")

def press_d():
    handle_key("d")

def press_e():
    handle_key("e")

def press_f():
    handle_key("f")

def press_g():
    handle_key("g")

def press_h():
    handle_key("h")

def press_i():
    handle_key("i")

def press_j():
    handle_key("j")

def press_k():
    handle_key("k")

def press_l():
    handle_key("l")

def press_m():
    handle_key("m")

def press_n():
    handle_key("n")

def press_o():
    handle_key("o")

def press_p():
    handle_key("p")

def press_q():
    handle_key("q")

def press_r():
    handle_key("r")

def press_s():
    handle_key("s")

def press_t():
    handle_key("t")

def press_u():
    handle_key("u")

def press_v():
    handle_key("v")

def press_w():
    handle_key("w")

def press_x():
    handle_key("x")

def press_y():
    handle_key("y")

def press_z():
    handle_key("z")

# ------------- basic setup and start -------------

# draw the first apple and letter
draw_apple_and_letter()


# connect keys
wn.onkeypress(press_a, "a")
wn.onkeypress(press_b, "b")
wn.onkeypress(press_c, "c")
wn.onkeypress(press_d, "d")
wn.onkeypress(press_e, "e")
wn.onkeypress(press_f, "f")
wn.onkeypress(press_g, "g")
wn.onkeypress(press_h, "h")
wn.onkeypress(press_i, "i")
wn.onkeypress(press_j, "j")
wn.onkeypress(press_k, "k")
wn.onkeypress(press_l, "l")
wn.onkeypress(press_m, "m")
wn.onkeypress(press_n, "n")
wn.onkeypress(press_o, "o")
wn.onkeypress(press_p, "p")
wn.onkeypress(press_q, "q")
wn.onkeypress(press_r, "r")
wn.onkeypress(press_s, "s")
wn.onkeypress(press_t, "t")
wn.onkeypress(press_u, "u")
wn.onkeypress(press_v, "v")
wn.onkeypress(press_w, "w")
wn.onkeypress(press_x, "x")
wn.onkeypress(press_y, "y")
wn.onkeypress(press_z, "z")

wn.listen()
wn.update()
trtl.mainloop()




