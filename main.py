import pygame
import os
import random

pygame.font.init()
pygame.mixer.init()


WIDTH, HEIGHT = 900,500

WIN = pygame.display.set_mode(
    (WIDTH,HEIGHT)
)

pygame.display.set_caption(
    "Shooter Game"
)



WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(255,0,0)
YELLOW=(255,255,0)



FPS=60
VEL=5
BULLET_VEL=7
MAX_BULLETS=3


SHIP_W=55
SHIP_H=40



FONT=pygame.font.SysFont(
    "comicsans",
    40
)

BIG=pygame.font.SysFont(
    "comicsans",
    80
)



# assets


yellow_img=pygame.image.load(
    os.path.join(
        "Assets",
        "spaceship_yellow.png"
    )
)


red_img=pygame.image.load(
    os.path.join(
        "Assets",
        "spaceship_red.png"
    )
)


yellow_ship=pygame.transform.rotate(
    pygame.transform.scale(
        yellow_img,
        (SHIP_W,SHIP_H)
    ),
    90
)


red_ship=pygame.transform.rotate(
    pygame.transform.scale(
        red_img,
        (SHIP_W,SHIP_H)
    ),
    270
)



space=pygame.transform.scale(
    pygame.image.load(
        os.path.join(
            "Assets",
            "space.png"
        )
    ),
    (WIDTH,HEIGHT)
)




# ---------------------
# MENU
# ---------------------


def menu():

    while True:

        WIN.fill(BLACK)


        text=BIG.render(
            "1 PLAYER VS PLAYER",
            True,
            WHITE
        )

        WIN.blit(
            text,
            (180,150)
        )


        text2=BIG.render(
            "2 PLAYER VS AI",
            True,
            WHITE
        )

        WIN.blit(
            text2,
            (220,250)
        )


        pygame.display.update()



        for event in pygame.event.get():

            if event.type==pygame.QUIT:

                pygame.quit()
                quit()


            if event.type==pygame.KEYDOWN:


                if event.key==pygame.K_1:

                    return False


                if event.key==pygame.K_2:

                    return True







# ---------------------
# DRAW
# ---------------------


def draw(
    red,
    yellow,
    rb,
    yb,
    rh,
    yh
):

    WIN.blit(
        space,
        (0,0)
    )


    WIN.blit(
        yellow_ship,
        yellow
    )

    WIN.blit(
        red_ship,
        red
    )


    pygame.draw.rect(
        WIN,
        BLACK,
        (WIDTH//2-5,0,10,HEIGHT)
    )


    for b in yb:

        pygame.draw.rect(
            WIN,
            YELLOW,
            b
        )


    for b in rb:

        pygame.draw.rect(
            WIN,
            RED,
            b
        )



    WIN.blit(
        FONT.render(
            "PLAYER "+str(yh),
            True,
            WHITE
        ),
        (20,20)
    )


    WIN.blit(
        FONT.render(
            "ENEMY "+str(rh),
            True,
            WHITE
        ),
        (700,20)
    )



    pygame.display.update()








# ---------------------
# MAIN GAME
# ---------------------


def game(ai_mode):


    yellow=pygame.Rect(
        100,
        250,
        SHIP_W,
        SHIP_H
    )


    red=pygame.Rect(
        750,
        250,
        SHIP_W,
        SHIP_H
    )



    yb=[]
    rb=[]



    yh=10
    rh=10



    ai_timer=0



    clock=pygame.time.Clock()


    running=True



    while running:


        clock.tick(FPS)



        for event in pygame.event.get():


            if event.type==pygame.QUIT:

                pygame.quit()
                quit()



            if event.type==pygame.KEYDOWN:



                # yellow shooting

                if event.key==pygame.K_LCTRL:


                    if len(yb)<MAX_BULLETS:

                        yb.append(
                            pygame.Rect(
                                yellow.right,
                                yellow.centery,
                                10,
                                5
                            )
                        )



                # red player shooting

                if not ai_mode:


                    if event.key==pygame.K_RCTRL:


                        if len(rb)<MAX_BULLETS:

                            rb.append(
                                pygame.Rect(
                                    red.left,
                                    red.centery,
                                    10,
                                    5
                                )
                            )






        keys=pygame.key.get_pressed()



        # yellow player

        if keys[pygame.K_a]:

            yellow.x-=VEL


        if keys[pygame.K_d]:

            yellow.x+=VEL


        if keys[pygame.K_w]:

            yellow.y-=VEL


        if keys[pygame.K_s]:

            yellow.y+=VEL





        if ai_mode:


            # AI

            move=random.choice(
                [-1,0,1]
            )

            red.y+=move*4



            ai_timer+=1


            if ai_timer>45:


                if len(rb)<MAX_BULLETS:

                    rb.append(
                        pygame.Rect(
                            red.left,
                            red.centery,
                            10,
                            5
                        )
                    )

                ai_timer=0



        else:


            # second player

            if keys[pygame.K_LEFT]:

                red.x-=VEL


            if keys[pygame.K_RIGHT]:

                red.x+=VEL


            if keys[pygame.K_UP]:

                red.y-=VEL


            if keys[pygame.K_DOWN]:

                red.y+=VEL







        for b in yb[:]:


            b.x+=BULLET_VEL


            if red.colliderect(b):

                rh-=1
                yb.remove(b)


            if b.x>WIDTH:

                yb.remove(b)





        for b in rb[:]:


            b.x-=BULLET_VEL


            if yellow.colliderect(b):

                yh-=1
                rb.remove(b)


            if b.x<0:

                rb.remove(b)





        if yh<=0 or rh<=0:


            WIN.fill(BLACK)


            msg="PLAYER WINS" if rh<=0 else "ENEMY WINS"


            WIN.blit(
                BIG.render(
                    msg,
                    True,
                    WHITE
                ),
                (250,220)
            )


            pygame.display.update()

            pygame.time.delay(3000)

            return





        draw(
            red,
            yellow,
            rb,
            yb,
            rh,
            yh
        )







if __name__=="__main__":

    mode=menu()

    game(mode)
