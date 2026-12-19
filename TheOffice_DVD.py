import sys, pygame
pygame.init()

# size = width, height = 1000,700 
# screen = pygame.display.set_mode(size)

#Get screen resolution
info = pygame.display.Info()
width, height = info.current_w, info.current_h
screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)

speed = [2,2]
black = 0,0,0


# screensaver_=pygame.image.load("ball.jpeg")
screensaver_=pygame.image.load("DVD_screensaver.png")
divider = 2 #reduce the image size
new_widht = screensaver_.get_width()//divider
new_height = screensaver_.get_height()//divider
screensaver_ = pygame.transform.smoothscale(screensaver_, (new_widht, new_height))
screensaver_rect=screensaver_.get_rect(center = (width // divider, height // divider))

clock = pygame.time.Clock()
while 1:
	for event in pygame.event.get():
		if event.type== pygame.QUIT:
			pygame.quit()
			sys.exit()
		if event.type == pygame.KEYDOWN and event.type == pygame.K_ESCAPE: # press 'ESC' to quit
			pygame.quit()
			sys.exit()

	screensaver_rect = screensaver_rect.move(speed)
	if screensaver_rect.left<0 or screensaver_rect.right>width:
		speed[0] = -speed[0]
	if screensaver_rect.top<0 or screensaver_rect.bottom>height:
		speed[1] = -speed[1]
	# screen.fill(white)
	# screen.fill(black)
	screen.blit(screensaver_,screensaver_rect)
	pygame.display.flip()
	clock.tick(60)

