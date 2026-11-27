## Standard sprite positions.
##
## Every sprite is a 1024x1536 PNG with straight alpha, generated as a cowboy
## shot (mid-thigh up) with the figure filling the frame. 1080 / 1536 = 0.703125,
## so at that zoom the sprite is exactly as tall as the screen and its crop sits
## on the bottom edge. Do not hard-code xalign per line: pick one of these.

transform fw_center:
    zoom 0.703125
    xalign 0.5
    yalign 1.0

transform fw_left:
    zoom 0.703125
    xalign 0.20
    yalign 1.0

transform fw_right:
    zoom 0.703125
    xalign 0.80
    yalign 1.0

## Three on screen at once: slightly smaller so faces do not collide.
transform fw_three_left:
    zoom 0.58
    xalign 0.06
    yalign 1.0

transform fw_three_center:
    zoom 0.58
    xalign 0.5
    yalign 1.0

transform fw_three_right:
    zoom 0.58
    xalign 0.94
    yalign 1.0

## A slow settle used when someone steps out of the dark toward the camera.
transform fw_step_in:
    zoom 0.703125
    yalign 1.0
    xalign 0.5
    alpha 0.0
    linear 0.4 alpha 1.0

## Small drift so a held sprite is not perfectly still.
transform fw_breathe:
    zoom 0.703125
    yalign 1.0
    block:
        ease 3.0 yoffset 3
        ease 3.0 yoffset 0
        repeat
