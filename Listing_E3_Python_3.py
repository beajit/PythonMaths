#########################################################
#Attribute_generator.py
#
#Purpose:  Create the attributes for a character.
#Author:  Cody Jackson
#Date:  4/17/06
#
#Version 3
#   Changed to Python 3 using 2to3 script
#Version: 2
#   Changes - changed attribute variables to dictionaries
#########################################################

import dice_roller_Python_3 #multiDie

def setAttribute():
    """Generate value for an attribute."""
    
    attrib = dice_roller_Python_3.multiDie(2, 2)
    return attrib

def hitPoints(build, body_part = 3):
    """Generate hit points for each body part."""
    
    if body_part == 1:  #head
        hp = build
    elif body_part == 2:    #torso
        hp = build * 4
    elif body_part == 3:   #arms & legs
        hp = build * 2
    return hp

def makeAttrib():
    #---Make dictionary of attributes
    attrib_dict = {}    
    
    #---Get values for core attributes
    attrib_dict["str"] = setAttribute()    #strength
    attrib_dict["intel"] = setAttribute()  #intelligence
    attrib_dict["will"] = setAttribute()   #willpower
    attrib_dict["charisma"] = setAttribute()
    attrib_dict["build"] = setAttribute()
    attrib_dict["dex"] = setAttribute()     #dexterity
    
    #---Get values for secondary attributes
    attrib_dict["mass"] = (attrib_dict.get("build") * 5) + 15 #kilograms
    attrib_dict["throw"] = attrib_dict.get("str") * 2    #meters
    attrib_dict["load"] = (attrib_dict.get("str") 
		+ attrib_dict.get("build")) * 2   #kilograms

    return attrib_dict

##Get build value from attribute dictionary to calculate hp
attribs = makeAttrib()
build = attribs.get("build")

def makeHP(build):
    #---Make dictionary of hit points
    hp_dict = {}

    #---Get hit points
    hp_dict["head"] = hitPoints(build, 1)
    hp_dict["torso"] = hitPoints(build, 2)
    hp_dict["rarm"] = hitPoints(build)
    hp_dict["larm"] = hitPoints(build)
    hp_dict["rleg"] = hitPoints(build)
    hp_dict["lleg"] = hitPoints(build)

    return hp_dict

def test():
    """Show test values."""
    
    attribs = makeAttrib()
    build = attribs.get("build")
    hp = makeHP(build)
    print(attribs)
    print(hp)
    
if __name__ == "__main__":
    test()
