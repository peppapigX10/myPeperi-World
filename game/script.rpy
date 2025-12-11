define user = Character("[name]")
define f = Character("Flora")
define lad = Character("Lad")
define gent = Character("Gent")
define de = Character("Mula Detector")
define ec = Character("Emberling Collector")

default fShopL1 = 0
default fDineL1 = 0
default fWorkL1 = 0
default money = 0
default name = "Player"
default elClicks = 0
default iL1 = 0
default s1Items = ["s1jewe_30","s1jewe_20"]
default current_item = 0
default shopActivate1 = 0

# label start:
#     $ name = renpy.input("Type your name:")
#     show flora at right
#     f "Hi [name], I'm Flora"
#     hide flora
#     show hands at center 
#     f "welcome to myPeperi World"
#     f "Let me pull up the map"
#     scene map_peperi
#     f "This is the map"
#     jump map_scene

# label map_scene:
#     scene map_peperi
#     f "Seems normal right, trees, mountains? But here nothing makes sense"
#     menu:
#         "Which land are you interested in knowing more, take a good look before deciding"
#         "Embertin (top-left)":
#             scene land1
#             f "Embertin is full of resources, at the mountains you can find Emberlings used to make magical weapons, tools and spells. There are shops, restaurants and a place to stay."
#             jump map_scene
#         "Moonwhisper (top-right)":
#             scene land2
#             f "Moonwhisper is the most luxurious stay with plentiful food. Located at Moonwhisper is the Church with a place for up to 10 humans to stay. Outside is a hotspring. Humans in Moonwhisper get food from game (hunt)."
#             jump map_scene
#         "Silvershore (bottom-right)":
#             scene land3
#             f "Silvershore has waterbody with magical creatures like Uniwhales (whale species) and Dowhims (dolphin species), they are friendly and won't bite you. Silvershore has the island's most fisherman gathered there."
#             jump map_scene
#         "Katlivera (smallest)":
#             scene land4
#             f "Smallest island is Katlivera, a place where cats live. Main food source is fish and potatoes."
#             jump map_scene
#         "Explore the land":
#             jump explore_land

# label explore_land:
#     menu:
#         "Which land do you want to explore?"
#         "Explore Embertin":
#             scene land1 with dissolve
#             scene land1 with pixellate
#             f "Welcome to Embertin, the land of weapons, tools and spells."
#             f "You need money to buy things from this island, you can visit the shop and restaurant though. I'll show you how to get pixels (currency) later."
#             jump embertin_land1

#label embertin_land1
label start:
    menu:
        "Where would you like to visit?"
        "Shop":
            jump shop_land1
        "Restaurant":
            jump dine_land1
        "Work for pixels":
            jump work_land1

label shop_land1:
    scene shop_land1_img
    if fShopL1 == 0:
        show lad at right
        lad "Welcome to the EmberShop."
        $ fShopL1 = 1
        hide lad
    $ money = elClicks*2
    de "You have [money] currently stored."
    if money == 0:
        show lad at right
        lad "Go to the mountains and work for pixels, then come back and check the shop."
        hide lad
    else:
        $ shopActivate1 = True
        jump shopStart1

label shopStart1:
    $ shopActivate1 = True
    while shopActivate1==True:
        scene shop_land1
        python:
            renpy.show(s1Items[current_item], at_list=[Transform(xalign=0.5, yalign=0.5)])
        call screen s1navigation()
    jump dine_land1
    # jump embertin_land1
    
    

label dine_land1:
    if fDineL1 == 0:
        gent "Welcome to Emmine Restaurant"
        $ fDineL1 = 1
    $ money = elClicks*2
    de "You have [money] currently stored."
label work_land1:
    scene mountains_work
    if fWorkL1 == 0:
        f "This is where you can collect Emberlings"
        show hands at center 
        f "You didn't think you need to hand pick Emberlings?"
        f "If you press the emberling one time you get two pixels"
        $ fWorkL1 = 1
    else:
        ec "1 click = 2 pixels"
    hide hands
    call screen collect_emberlings

screen collect_emberlings():

    text "Emberlinks:[elClicks]" xalign 0.5 yalign 0.1

    imagebutton:
        idle "elCollector.png"
        hover "elcollector_hover.png"
        xalign 0.5
        yalign 0.5
        action [SetVariable("elClicks", elClicks + 1), Show("collect_emberlings")]

    textbutton "Back":
        xalign 0.9
        yalign 0.9
        action Jump("shop_land1")
        # action Jump("embertin_land1")

#inventory $ inventory = ["sword", "potion"]

screen s1navigation():
    imagebutton:
        idle "lButton.png"
        xalign 0.15
        yalign 0.5
        action [SetVariable("current_item",max(0, current_item-1)),Jump("shopStart1")]

    imagebutton:
        idle "rButton.png"
        xalign 0.85
        yalign 0.5
        action [SetVariable("current_item", min(len(s1Items)-1, current_item+1)),Jump("shopStart1")]
    
    imagebutton:
        idle "backButton.png"
        xalign 0.9
        yalign 0.9
        action [SetVariable("shopActivate1",False),Jump("dine_land1")]
        # action Jump("Embertin_land1")
    
    
label end:
    f "Thanks for visiting, you did well, see you next time? =^..^= BOOP"












