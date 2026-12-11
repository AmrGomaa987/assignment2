
def area(shape, *dimensions):
    if shape == "circle":
        radius = dimensions[0]
        result = 3.14 * radius * radius
        print("Circle Area:", result)

    elif shape == "rectangle":
        length = dimensions[0]
        width = dimensions[1]
        result = length * width
        print("Rectangle Area:", result)


area("circle", 5)
area("rectangle", 4, 6)
