
def get_screen_pos(obj):
    pos = []
    pos.append(obj.x - obj.width // 2)
    pos.append(obj.y - obj.height // 2)
    return pos

def update_bounding_box(obj):
    obj.bb_left = obj.x - obj.width // 2
    obj.bb_right = obj.x + obj.width // 2

    obj.bb_top = obj.y + obj.height // 2
    obj.bb_bottom = obj.y - obj.height // 2