import constants

def get_screen_pos(obj):
    pos = []
    pos.append(obj.x - obj.width // 2)
    pos.append(obj.y - obj.height // 2)
    return pos

def clamp(val, min, max):
    if val < min:
        return min
    if val > max:
        return max
    return val

def constrain(obj):
    obj.x = clamp(obj.x, obj.width // 2, constants.SCREEN_WIDTH - obj.width // 2)
    obj.y = clamp(obj.y, obj.height // 2, constants.SCREEN_HEIGHT - obj.height // 2)

def update_bounding_box(obj):
    obj.bb_left = obj.x - obj.width // 2
    obj.bb_right = obj.x + obj.width // 2

    obj.bb_top = obj.y + obj.height // 2
    obj.bb_bottom = obj.y - obj.height // 2

def collide(obj1, obj2):
    radius1 = (obj1.bb_right - obj1.bb_left) / 2
    radius2 = (obj2.bb_right - obj2.bb_left) / 2

    distance = ((obj1.x - obj2.x) ** 2 + (obj1.y - obj2.y) ** 2) ** 0.5
    if distance < radius1 + radius2:
        return True
    return False
