import pygame
import time
pygame.init()

WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("birthday animation")
card_image = pygame.image.load("birthday_card_pic.jpg")
card_image = pygame.transform.scale(card_image,(WIDTH,HEIGHT))
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()    
    screen.fill("white")
    pygame.display.update()




    cake_image = pygame.image.load("cake_pic.jpg")
    #cake_image = pygame.transform.scale(card_image,(WIDTH,HEIGHT))   


    box_image = pygame.image.load("box_opening_pic.jpg")
    #box_image = pygame.transform.scale(box_image,(WIDTH,HEIGHT))
    
    font = pygame.font.SysFont("Times New Roman",72)
    text_happy = font.render("Happy",True,"black")
    text_birthday = font.render("birthday",True,"black")
    text_1 = font.render("1",True,"black")
    text_2 = font.render("2",True,"black")
    text_3 = font.render("3",True,"black")
    text_4 = font.render("4",True,"black")
    text_5 = font.render("5",True,"black")

    
    
    screen.blit(text_1,(300,300))
    pygame.display.update()
    time.sleep(1)
    text_1 = font.render("1",True,"white")

    screen.blit(text_1,(300,300))
    screen.blit(text_2,(300,300))
    pygame.display.update()
    time.sleep(1)
    text_2 = font.render("2",True,"white")

    screen.blit(text_2,(300,300))
    screen.blit(text_3,(300,300))
    pygame.display.update()
    time.sleep(1)
    text_3 = font.render("3",True,"white")

    screen.blit(text_3,(300,300))
    screen.blit(text_4,(300,300))
    pygame.display.update()
    time.sleep(1)
    text_4 = font.render("4",True,"white")

    screen.blit(text_4,(300,300))
    screen.blit(text_5,(300,300))
    pygame.display.update()
    time.sleep(1)
    text_5 = font.render("5",True,"white")
    screen.blit(text_5,(300,300))

    screen.blit(card_image,(0,0))
    screen.blit(text_happy,(210,180))
    screen.blit(text_birthday,(180,264))
    pygame.display.update()
    time.sleep(5)
    
    screen.blit(cake_image,(0,0))
    pygame.display.update()
    time.sleep(5)
    
    screen.blit(box_image,(0,0))
    pygame.display.update()
    time.sleep(5)
    pygame.quit()

