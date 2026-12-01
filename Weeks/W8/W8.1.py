pixel = "1"
space = "0"

def treep(bark,width,height,offset,trees):
    for i in range(height):
        x = height-i-1
        y = 2*i+1*width
        z = height-i-1+offset
        print((space*x+pixel*y+space*z)*trees)
    
    for n in range(bark):
        x1 = height-bark-1
        y1 = 2*bark+1*width
        z1 = height-bark-1+offset
        print((space*x1+pixel*y1+space*z1)*trees)

        
bark = 3
width = 1
height = 10
offset = 10
trees = 2

treep(bark,width,height,offset,trees)