```python
# This will give us the center position.  Let's translate to upper left.
def screen_position(obj):
    position = []
    position.append(obj.x - obj.width // 2)
    position.append(obj.y - obj.height // 2)
    return position

def update_bounding_rect(obj):
    obj.bb_top = obj.y + obj.height // 2
    obj.bb_bottom = obj.y - obj.height // 2
    obj.bb_left = obj.x - obj.width // 2
    obj.bb_right = obj.x + obj.width // 2 
```
