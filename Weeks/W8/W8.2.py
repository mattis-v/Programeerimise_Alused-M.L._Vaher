pixel = "O"
space = "*"
divider = "I"

def triangle(height,offset):
    for i in range(height):
        x = height-i-1
        y = 2*i+1

        x1 = 2*(height-i)-1
        y1 = i
        print((space*x+pixel*y+space*x) + (space*offset) + (divider) + (space*offset) + (space*y1+pixel*x1+space*y1))

height = 10
offset = 2

triangle(height,offset)