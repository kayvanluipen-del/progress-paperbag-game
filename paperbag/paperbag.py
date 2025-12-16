import pgzrun
import random 

WIDTH=1000
HEIGHT=600
CENTER_X=WIDTH/2
CENTER_Y=HEIGHT/2
TITLE="paperbag game"
game_over=False
game_complete=False

CENETER=(CENTER_X,CENTER_Y)
ITEMS=["plasticbag","battery","chips","bottle"]
items=[]
speed=10
animation=
def draw():
    global game_over,game_complete
    screen.clear()
    screen.blit("bgpaperbag.png",(0,0))
    if game_over:
        display_message("game over","try again")
    elif game_complete:
        display_message("you won")
    else:
        for item in items:
            item.draw()

def unpdate():
    global items
    if len(itm)==0:
        items=make_items(current_level)

def make_items():
    items_to_create=




def create_items(item_to_create):
    new_items=[]
    for option in items_to_create:
        item= Actor(option+ "img")
        new_item.append(item)
    return new_items


def get_option_to_create(number_of_extra_items):
    items_to_create=[paper]
    for i in range(0, number_of_extra_items):
        random_option=random.choce(ITEMS)
        item_to_create.append(random.choice)
    return new_item


def layout_items():
    number_of_gaps=len(items_to_layout)+1
    gaps_size= WIDTH/number_of_gaps
    random.shuffle(items_to_layout)
    for index, item in enumerate(itmes_to_layout):
        new_x_pos=(index+1)*gaps_size
        item.x=new_x_pos


def animate_items():
    global animations
    for item in items_to_animate:
        duration=START_SPEED-current_level
        item.anchor=("center","bottom")
        animation=animate(item,duration=duration,)
        animation.append(animation)
    





pgzrun.go()