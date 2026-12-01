import drawly
from moody import Moody

def main():
    drawly.start("Dr. Moody", dimensions=(1080, 500), terminal=True)

    start_smile = True
    start_happy = True
    start_dark_eyes = True

    professor = Moody(start_smile, start_happy, start_dark_eyes)
    professor.draw_face()

    done = False

    drawly.terminal_output("Welcome to Dr. Moody!!!")
    drawly.terminal_output()

    while not done:
        drawly.terminal_output("Change My Face")
        mouth = "frown" if professor.is_smile() else "smile"
        emotion = "angry" if professor.is_happy() else "happy"
        eyes = "green" if professor.is_dark_eyes() else "black"
        drawly.terminal_output("\t1) Make me", mouth)
        drawly.terminal_output("\t2) Make me", emotion)
        drawly.terminal_output("\t3) Make my eyes", eyes)
        drawly.terminal_output("\t0) Quit")

        menu = drawly.terminal_input("Enter a selection: ")

        if menu == "1":
            professor.change_mouth()
        elif menu == "2":
            professor.change_emotion()
        elif menu == "3":
            professor.change_eyes()
        else:
            done = True

    drawly.terminal_output("Thanks for Playing")

main()
