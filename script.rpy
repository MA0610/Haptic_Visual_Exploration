
define e = Character("Player")

label start:

    # Scene 1: Touching the Water
    scene beach_day with dissolve
    e "I step onto the cool sand, the sound of waves crashing gently in the distance."
    e "I dip my fingers into the water, the cool liquid slipping through my fingers, as if alive."

    show water_ripple at center with dissolve
    $ renpy.pause(1)

    e "The water moves like liquid silk, flowing and pushing against me with a soft, constant pressure."
    e "I feel the water's movement all around me... Would I stay and explore, or move forward?"

    menu:
        "Stay and feel the water more":
            e "I let the water surround me, letting my hand move deeper into the waves, feeling the current."
            $ renpy.pause(2)
            e "It’s soothing, almost like I can hear the water calling to me."
            e "I pull my hand out and take a step back, leaving the gentle water behind."

        "Move forward":
            e "I pull my hand out and take a step back, leaving the gentle water behind."
            $ renpy.pause(2)

    # Transition to next scene
    jump rough_terrain

label rough_terrain:
    # Scene 2: Rough Terrain
    scene rocky_terrain with dissolve
    e "I step onto jagged rocks. My foot sinks slightly into the earth beneath."
    e "The ground is unforgiving, every step sharp and uncomfortable, as if the earth itself is trying to resist my presence."
    e "I look ahead trying to find an escape from the harsh terrain."
    e "In front I see a cave entrance, dark and inviting."


    show cave_entrance at center with dissolve
    $ renpy.pause(2)

    e "I enter the cave to step out the rough ground and into the cool darkness."


    # Transition to next scene
    $ renpy.pause(2)
    jump beneath_the_earth

label beneath_the_earth:
    # Scene 3: Beneath the Earth
    scene cave_inside with dissolve
    e "The air grows colder as I descend into the earth, the light fading with every step."
    e "I run my hand along the damp stone walls, feeling the uneven texture beneath my fingers. Cold. Wet. Solid."
    e "The stone is ancient, as if the very earth itself is holding me in its embrace. Every touch is firm, unyielding."
    e "I stop to listen to the sounds of the cave... The faint drip of water, the murmur of the earth."

    e "I step further, the air getting thicker. The deeper I go, the more intimate the walls become. I feel like they’re wrapping around me."
    e "I press my back against the cold stone, feeling its solid presence. It’s grounding, yet isolating."
    e "I'm unsure of how long I stayed in there but eventually, I find a way out, walking back to the surface."
    $ renpy.pause(3)


label return_to_ocean:
    # Scene 4: Return to the Ocean
    scene beach_night with dissolve
    e "I return to the beach, the sound of the waves calling to me once again."
    e "This time, the water feels different—deeper, more powerful, as if the ocean is welcoming me back."

    show water_ripple_night at center with dissolve
    $ renpy.pause(2)

    e "I step into the water, feeling the cool rush of the tide as it moves around me. The sensation is strong, almost as if the ocean is touching me in return."
    e "I feel the waves pushing against me, but this time, I’m ready for it."

    e "I stand there, the water rising to my knees, feeling the pulse of the ocean beneath me, as if it’s alive. I am a part of it."

    e "This is the final embrace—the water, the earth, the sun, all converging in this moment. And I am here, feeling it all."

    # End of the game
    $ renpy.pause(2)
    return
