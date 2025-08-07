def calculate_drop_position(drop_x, drop_y, offset_x, offset_y):
    "(-Y)+offset.x + (X) + offset.y  = oDrop.x + oDrop.y 로 계산됨"


    calc_x = (drop_y - offset_y)
    calc_y = (offset_x- drop_x)


    return calc_x, calc_y