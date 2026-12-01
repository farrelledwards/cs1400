import drawly
SCREEN_WIDTH = 1080
SCREEN_HEIGHT = 500
HEAD_X = SCREEN_WIDTH // 2
HEAD_Y = SCREEN_HEIGHT // 2
HEAD_RADIUS = 225

EYE_X = HEAD_X
EYE_Y = HEAD_Y - 150
EYE_RADIUS = 25
EYE_OFFSET = 50

class Moody:
    def __init__(self, smile, happy, dark):
        self.smile = smile
        self.happy = happy
        self.dark = dark

    def draw_face(self):

        self.draw_head()
        self.draw_eyes()
        self.draw_mouth()
        drawly.redraw()

    def draw_head(self):
        if self.happy:
            drawly.set_color("yellow")
        else:
            drawly.set_color("red")
        drawly.circle(HEAD_X, HEAD_Y, HEAD_RADIUS)

    def draw_eyes(self):
        if self.dark:
            print("black")
            drawly.set_color("black")
        else:
            print("green")
            drawly.set_color("green")
        drawly.circle(EYE_X - EYE_OFFSET, EYE_Y, EYE_RADIUS)
        drawly.circle(EYE_X + EYE_OFFSET, EYE_Y, EYE_RADIUS)

    def draw_mouth(self):
        pass

    def change_mouth(self):
        self.smile = not self.smile
        self.draw_face()

    def change_emotion(self):
        self.happy = not self.happy
        self.draw_face()

    def change_eyes(self):
        self.dark = not self.dark
        self.draw_face()

    def is_smile(self):
        return self.smile

    def is_happy(self):
        return self.happy

    def is_dark_eyes(self):
        return self.dark