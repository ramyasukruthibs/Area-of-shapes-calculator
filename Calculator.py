import math


while True:
    print('1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit')
    choice=int(input('which shape?:'))
    
    if choice==1:
         base=float(input('enter base:'))
         height=float(input('enter height:'))
         print(f'base={base}\nheight={height}')
         tri_area=(height*base)/2
         print(f'The area is {tri_area}\n')

    elif choice==2:
        length=float(input('enter length:'))
        width=float(input('enter width:'))
        print(f'length={length}\nwidth={width}')
        rect_area=length*width
        print(f'the area is {rect_area}\n')
    
    elif choice==3:
        side=float(input('enter the side:'))
        print(f'side={side}')
        sq_area=side**2
        print(f'area is {sq_area}\n')
    
    elif choice==4:
        radius=float(input('enter radius:'))
        print(f'radius={radius}')
        area=math.pi*radius**2
        print(f'area is {area}\n')
    
    elif choice==5:
        print('exited\n')
        break
    
    else:
        print('invalid\n')
        