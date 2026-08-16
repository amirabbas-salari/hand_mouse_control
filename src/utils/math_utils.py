import math



def distance(p1,p2,width,height):

    x1 = p1.x * width
    y1 = p1.y * height


    x2 = p2.x * width
    y2 = p2.y * height


    return math.sqrt(
        (x2-x1)**2 +
        (y2-y1)**2
    )



def map_value(
        value,
        in_min,
        in_max,
        out_min,
        out_max
):

    return (
        (value-in_min)
        *
        (out_max-out_min)
        /
        (in_max-in_min)
    )