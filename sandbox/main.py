# Cool Sandbox
# Import a library of functions called 'pygame'
import pygame
# Import Math Functions
import math
# Initialize the game engine
pygame.init()
# Import script
import speech
# Import textwrap to keep text from being split
import textwrap

# Define some colors and values
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
DARKGREEN = (1, 50, 32)
GREY = (139, 139, 139)
BROWN = (102, 51, 0)
# REDS
RED = (255, 0, 0)
DARKRED = (102, 0, 0)
LIGHTRED = (252, 163, 157)
MEDIUMRED = (255, 134, 134)
DARKISHRED = (161, 2, 2)

GREY = (43, 43, 43)
LIGHTGREY = (180, 180, 180)

#---------------DRAWING FUNCTION-----------------

# Set the width and height of the screen
size=[1200,800]
screen=pygame.display.set_mode(size)

pygame.display.set_caption("Cool Game")

# Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock=pygame.time.Clock()

def draw_terrence():
# Draw Terrence    
    pygame.draw.rect(screen, BLACK, [535, 298, 60, 200])
    pygame.draw.rect(screen, RED, [545, 298, 40, 200])
    pygame.draw.ellipse(screen, BLACK, [470, 160, 190, 190], 99)

# Draw Terrence face based on his stress level
    if stress == 100:
        pygame.draw.ellipse(screen, WHITE, [480, 170, 170, 170])
    elif stress < 100 and stress >= 90:
        pygame.draw.ellipse(screen, LIGHTRED, [480, 170, 170, 170])
    elif stress >= 80:
        pygame.draw.ellipse(screen, DARKISHRED, [480, 170, 170, 170])
    else:
        pygame.draw.ellipse(screen, RED, [480, 170, 170, 170])

# Draw sunglasses
    pygame.draw.rect(screen, GREY, [495, 265, 60, 25])
    pygame.draw.rect(screen, GREY, [570, 265, 60, 25])
    pygame.draw.rect(screen, BLACK, [495, 265, 60, 25], 5)
    pygame.draw.rect(screen, BLACK, [570, 265, 60, 25], 5)
    pygame.draw.rect(screen, BLACK, [555, 270, 15, 6])
    pygame.draw.rect(screen, BLACK, [480, 270, 15, 6])
    pygame.draw.rect(screen, BLACK, [630, 270, 25, 6])
    
def draw_matt_text(sentence_one, sentence_two, sentence_three, sentence_four, sentence_five):
    # Draw rectangle and border
    pygame.draw.rect(screen, BLACK, [50, 500, 1100, 280])    
    pygame.draw.rect(screen, WHITE, [50, 500, 1100, 280], 4)

    # Draw text
    # Define font
    font = pygame.font.SysFont("Times New Roman", 40, False, False)
    # Assign text values
    line_one = font.render("Edmund: " + sentence_one, False, WHITE)
    line_two = font.render(sentence_two, False, WHITE)
    line_three = font.render(sentence_three, False, WHITE)
    line_four = font.render(sentence_four, False, WHITE)
    line_five = font.render(sentence_five, False, WHITE)
    # Blit text
    screen.blit(line_one, (64, 510))
    screen.blit(line_two, (64, 555))
    screen.blit(line_three, (64, 600))
    screen.blit(line_four, (64, 645))
    screen.blit(line_five, (64, 690))

def draw_terrence_text(sentence_one, sentence_two, sentence_three, sentence_four, sentence_five):
    # Draw rectangle and border
    pygame.draw.rect(screen, BLACK, [50, 500, 1100, 280])    
    pygame.draw.rect(screen, WHITE, [50, 500, 1100, 280], 4)

    # Draw text
    # Define font
    font = pygame.font.SysFont("Times New Roman", 40, False, False)
    # Assign text values
    line_one = font.render("Terrence: " + sentence_one, False, RED)
    line_two = font.render(sentence_two, False, RED)
    line_three = font.render(sentence_three, False, RED)
    line_four = font.render(sentence_four, False, RED)
    line_five = font.render(sentence_five, False, RED)
    # Blit text
    screen.blit(line_one, (64, 510))
    screen.blit(line_two, (64, 555))
    screen.blit(line_three, (64, 600))
    screen.blit(line_four, (64, 645))
    screen.blit(line_five, (64, 690))

def draw_questions(sentence_one_1, sentence_one_2, sentence_two_1, sentence_two_2, sentence_three_1, sentence_three_2):
    
    # Draw rectangle and border
    # Draw top rectangle
    pygame.draw.rect(screen, BLACK, [50, 310, 1100, 140])
    pygame.draw.rect(screen, WHITE, [50, 310, 1100, 140], 4),
    # Draw middle rectangle
    pygame.draw.rect(screen, BLACK, [50, 480, 1100, 140])
    pygame.draw.rect(screen, WHITE, [50, 480, 1100, 140], 4)
    # Draw bottom rectangle
    pygame.draw.rect(screen, BLACK, [50, 650, 1100, 140])    
    pygame.draw.rect(screen, WHITE, [50, 650, 1100, 140], 4)

    # Draw text
    # Define font
    font = pygame.font.SysFont("Times New Roman", 40, False, False)
    # Assign text values
    # Draw top text
    line_one_1 = font.render("Edmund: " + sentence_one_1, False, WHITE)
    line_one_2 = font.render(sentence_one_2, False, WHITE)
    # Draw middle text
    line_two_1 = font.render("Edmund: " + sentence_two_1, False, WHITE)
    line_two_2 = font.render(sentence_two_2, False, WHITE)
    # Draw bottom text
    line_three_1 = font.render("Edmund: " + sentence_three_1, False, WHITE)
    line_three_2 = font.render(sentence_three_2, False, WHITE)
  
    # Blit text
    screen.blit(line_one_1, (64, 330))
    screen.blit(line_one_2, (64, 380))
    screen.blit(line_two_1, (64, 500))
    screen.blit(line_two_2, (64, 550))
    screen.blit(line_three_1, (64, 670))
    screen.blit(line_three_2, (64, 720))

def draw_stress():
    # Define common text properties
    # Define a font
    font = pygame.font.SysFont('Franklin Gothic Medium', 50)
    if stress < 10:
        # Draw rectangle border
        pygame.draw.rect(screen, BLACK, [1050, 0, 95, 60])
        pygame.draw.rect(screen, WHITE, [1050, 0, 95, 60], 4)

        # Render text
        text = font.render(str(stress) + "%", False, WHITE)
        # Blit text to screen, enlarge box if stress = 100
        screen.blit(text, (1060, 0))
    elif stress == 100:
        # Draw rectangle border
        pygame.draw.rect(screen, BLACK, [1050, 0, 145, 60])
        pygame.draw.rect(screen, RED, [1050, 0, 145, 60], 4)

        # Render text
        text = font.render(str(stress) + "%", False, RED)
        # Blit text to screen, enlarge box if stress = 100
        screen.blit(text, (1060, 0))
    elif stress < 100:
        # Draw rectangle border
        pygame.draw.rect(screen, BLACK, [1050, 0, 120, 60])
        pygame.draw.rect(screen, WHITE, [1050, 0, 120, 60], 4)

        # Render text
        text = font.render(str(stress) + "%", False, RED)
        # Blit text to screen, enlarge box if stress = 100
        screen.blit(text, (1060, 0))

def update_stress(amount):
    # Update stress
    global stress 
    stress = stress + amount
    draw_stress()

def token_time():
    # Fade the screen a little
    surface = pygame.Surface((1200, 800))
    surface.fill(GREY)
    surface.convert_alpha
    alpha = 180
    surface.set_alpha(alpha)
    screen.blit(surface, (0, 0))
    # Draw a pause text
    pause_font = pygame.font.SysFont("Pixelify Sans", 94, True, False)
    text = pause_font.render("PAUSE ||", False, WHITE)
    screen.blit(text, (480, 380))
    pygame.display.update()

    # Take in the stress change as chosen by the user
    congrat = textwrap.fill("You managed to obtain a stress of 0%! Nice job! As a reward, you get to change Terrence's stress value from -50 to 50!", 100)    
    print(congrat)
    change = (input("Enter your chosen value into the console: "))
    # Make sure change is a valid input
    try:
        change = int(change)
        if change >= -50 and change <= 50:
            update_stress(change)
        else:
            print("Invalid input!")
            token_time()
    except ValueError:
        print("That's not an int!")
        token_time()
# -------------- Main Program Loop --------------

stress = 55
image = pygame.image.load('interrogation-normal.jpg')
screen.blit(image, (0, 0))
draw_terrence()
draw_stress()
while done==False:
    # Event Processing
    # What you're probably looking for...

    #draw_matt_text(speech.intro[1][0:55], "Eric is my #1 opp eric stinky head fatty ", "I like donuts", "I dislike functionizing it is lots of hard work!", "eggs lamao")
    #draw_matt_text('', '', '', '','')
    #draw_terrence_text("Eric stinky poopy stinky doo lorem ipsum dolor sit amet", "Eric is a big fat stinky loser head", "Eric is my #1 opp eric stinky head fatty ", "I like donuts", "I dislike functionizing it is lots of hard work!")
    #draw_questions(speech.speech_1[1], "", speech.speech_2[1], "", speech.speech_3[1][0:55], speech.speech_3[1][56:105])
    screen.fill(BLACK)
    # Blit top screen text
    trans_text = pygame.font.SysFont('Times New Roman', 49, True, False)
    sentence = trans_text.render("You win... but at what cost?", False, WHITE)
    # Blit newspaper
    newspaper = pygame.image.load('newspaper.png')
    newspaper = pygame.transform.scale(newspaper, (1200 * 0.75, 800 * 0.75))
    screen.blit(newspaper, (125, 90))
    screen.blit(sentence, (310, 40))
    # Blit bottom text
    # Choose a font
    end_font = pygame.font.SysFont("Times New Roman", 22, False, False)
    # Render font
    end_sentence_one = end_font.render("Bank teller admits to fraud!", False, WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                done=True
            elif event.key == pygame.K_1:
                stress = 85
            elif event.key == pygame.K_2:
                stress = 95
            elif event.key == pygame.K_3:
                stress = 100
            elif event.key == pygame.K_4:
                stress = 50
            elif event.key == pygame.K_5:
                token_time()
            
    # Game logic should go here 

    pygame.display.update()
    # Clears screen to white

    # Drawing code should go here

    clock.tick(20)
    pygame.display.flip()

    #done=True


#pygame.quit()