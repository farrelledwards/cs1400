#### Add Import Statement(s) as needed ####
from chessboard import draw_chessboard
#### End Add Import Statement(s) ####

def main():
#### Add Code to get input from user ####
    start_x = int(input("start position (x): "))
    start_y = int(input("start position (y): "))
    width = input("Width: ")
    height = input("Height: ")
#### End Add Code to get input from user ####

    if width == "" and height == "":
        draw_chessboard(start_x, start_y)
    elif height == "":
        draw_chessboard(start_x, start_y, width=int(width))
    elif width == "":
        draw_chessboard(start_x, start_y, height=int(height))
    else:
        draw_chessboard(start_x, start_y, int(width), int(height))

main()