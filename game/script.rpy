# The script of the game goes in this file.
# The game starts here.


default persistent.last_ending = 0
default persistent.credits_seen = False
default clicks = 0
default day = 1
default drive = False


init python:
    import random

   
    type_sounds = [
        "audio/text3.mp3", 
    ]

    def typing_callback(event, interact=True, **kwargs):
        if not interact:
            return

        if event == "show":
                      
            for _ in range(100):
                renpy.sound.queue(
                    random.choice(type_sounds),
                    channel="sound",
                    loop=False
                )

        elif event in ("slow_done", "end"):
            
            renpy.sound.stop(channel="sound")


define ex = Character("Her", color = "#ABABAB", callback=typing_callback)
define you = Character("You", color = "#ABABAB", callback=typing_callback)
define co = Character("Your Coworker", color = "ABABAB", callback = typing_callback)
define voice = Character("A Voice", color = "ABABAB", callback = typing_callback)
define body = Character("A Tall Woman with Pale Skin", color = "#ABABAB", callback = typing_callback)
define hair = Character("A Man with Long Black Hair", color = "ABABAB", callback = typing_callback)
define hands = Character("A Girl with Moles on her Hands", color = "#ABABAB", callback = typing_callback)
define eyes = Character("A Boy with Blue Eyes", color = "#ABABAB", callback = typing_callback)

default persistent.endings_seen = {
    "1": False,
    "2": False,
}

image eyes_idle:
    "eyes_bar_fidget1.png"
    pause 0.3
    "eyes_bar_fidget2.png"
    pause 0.3
    "eyes_bar_fidget3.png"
    pause 0.3
    "eyes_bar_fidget2.png"
    pause 0.3
    repeat

image hair_idle:
    "hair_bar_bounce1.png"
    pause 0.3
    "hair_bar_bounce3.png"
    pause 0.3
    "hair_bar_bounce2.png"
    pause 0.3
    "hair_bar_bounce3.png"
    pause 0.3
    repeat

image hands_idle:
    "hands_bar_write1.png"
    pause 0.3
    "hands_bar_write2.png"
    pause 0.3
    "hands_bar_write3.png"
    pause 0.3
    "hands_bar_write2.png"
    pause 0.3
    repeat

image body_idle:
    "body_bar_swivel1.png"
    pause 0.4
    "body_bar_swivel2.png"
    pause 0.3
    "body_bar_swivel3.png"
    pause 0.4
    "body_bar_swivel2.png"
    pause 0.3
    repeat

screen selector():
    if day == 3:
        add "missing.png"
    imagebutton:
        idle "eyes_idle"
        hover "eyes_bar_hover.png"
        focus_mask True
        action Jump("wrong")
    if day == 1 or day == 2:
        imagebutton:
            idle "hair_idle"
            hover "hair_bar_hover.png"
            focus_mask True
            action If(day == 1, Jump("wrong"), Jump("hair_c"))
    imagebutton:
        idle "hands_idle"
        hover "hands_bar_hover.png"
        focus_mask True
        action If(day == 3, Jump("hands_c"), Jump("wrong"))
    if day == 1:
        if not drive:
            imagebutton:
                idle "co_bar.png"
                hover "co_bar_hover.png"
                focus_mask True
                action Jump("counter")
        imagebutton:
            idle "body_idle"
            hover "body_bar_hover.png"
            focus_mask True
            action Jump("body_c") 
    if day == 1:
        text "Find a tall woman with pale skin." xpos 0.5 ypos 0.05 xanchor 0.5
    elif day == 2:
        text "Find a man with long, black hair." xpos 0.5 ypos 0.05 xanchor 0.5
    elif day == 3:
        text "Find a girl with moles on her hands." xpos 0.5 ypos 0.05 xanchor 0.5
    
define eyes_x = -20
define eyes_y = -10
default eyes_hovered = False

init python:
    def follow_mouse(trans, st, at):
        mx, my = renpy.get_mouse_pos()

        if mx is None or my is None:
            return 0

        trans.xoffset = (mx - eyes_x) * 0.02
        trans.yoffset = (my - eyes_y) * 0.02

        return 0

transform eyes_follow:
    function follow_mouse

transform blink:
    alpha 0.0
    pause 2.5
    linear 0.05 alpha 1.0
    pause 0.1
    linear 0.05 alpha 0.0
    repeat

transform invisible:
    alpha 0.0

screen eyes_c():
    add ("eyes_select.png" if eyes_hovered else "eyes_murder.png")
    add "pupils.png":
        xpos eyes_x
        ypos eyes_y
        at eyes_follow
    add "eyes_closed.png":
        at blink
    add "darkness.png"
    text "Find blue eyes." xpos 0.5 ypos 0.05 xanchor 0.5
    imagebutton: 
        idle "eyes_murder.png"
        hover "eyes_select.png"
        action Jump("reconnection")

        xpos 0.5
        ypos 0.5
        anchor (0.5, 0.5)

        focus_mask True
        hovered SetVariable("eyes_hovered", True)
        unhovered SetVariable("eyes_hovered", False)
        at invisible


label wrong:
    if day == 1:
        if drive == False:
            scene bar1
        else:
            scene bar_drive
    elif day == 2:
        scene bar2
    elif day == 3:
        scene bar3 
    hide screen selector with dissolve
    "That's not what i'm looking for."
    jump selection

label counter:
$ clicks += 1
if clicks == 1:
    jump wrong
elif clicks == 2:
    scene bar1
    hide screen selector with dissolve
    "She's still on her phone? {w=0.5}Didn't she just yell at me for slacking off?"
    jump selection
else: 
    jump co_c
return

screen time_skip(msg):
    text msg:
        xalign 0.5
        yalign 0.5
        size 60
        at transform:
            alpha 0.0
            linear 1.0  alpha 1.5
            pause 2.0
            linear 2.0 alpha 0.0

    timer 8.0 action Hide("time_skip")

transform floaty:
    yoffset 0
    linear 1.5 yoffset -10
    linear 1.5 yoffset 0
    repeat

transform slide_fade_right:
    xoffset 300    
    alpha 0.0
    linear 0.4 xoffset 0 alpha 1.0

transform slide_fade_left:
    xoffset -300
    alpha 0.0
    linear 0.4 xoffset 0 alpha 1.0

transform pose_jump:
    yoffset 0
    ease 0.1 yoffset -20
    ease 0.1 yoffset 0

transform exit_slide_right:
    ease 0.25 xoffset 80 alpha 0.0

transform exit_slide_left:
    ease 0.25 xoffset -80 alpha 0.0

transform fall_fade_out:
    subpixel True
    ease 0.3 yoffset 120 alpha 0.0

transform sway:
    subpixel True
    xalign 1.0
    yalign 1.0

    ease 0.6 xoffset -8 
    ease 0.6 xoffset 0 
    repeat

image bg black:
    "#000"
    alpha 0.0
    linear 0.5 alpha 1.0

image white:
    "#ffffff"

transform fade_in:
    alpha 0.0
    linear 0.4 alpha 1.0

transform credits_scroll:
    yanchor 0.0
    ypos 1.2
    linear 14.0 ypos -0.3

label start:
    stop music 
    scene breakup
    with fade
    you "Wait, Don't leave- {w=0.5} please. {w=1.0} Just tell me what I did wrong. {w=0.5}Tell me what I did wrong and i'll fix it, just- please don't-"
    ex "You didn't do anything wrong."
    you "then, why?"

label phone:
    $ renpy.stop_skipping()
    scene bar 
    with fade
    play sound "audio/phonecall.mp3" loop
    "Pick up."
    "Pick up pick up pick up pick up"
    stop sound
    "{i} The person you're dialing may not be available, please press-{/i}"
    $ renpy.play("audio/phonebeep.mp3", channel="sound")
    "Beep."
    "I should've known."
    "43 days since you left.{p}4,011 missed calls."
    "...but I still wait for you to pick up everytime."
    show co_angrywipe at left, slide_fade_left
    co "Hey, idiot."
    hide co_angrywipe
    show co_angry at left, pose_jump
    co "Since you're clearly not doing your job,{w=0.3} how about you make yourself useful by taking out the trash?"
    show co_pout at left
    hide co_angry
    you "Didn't I already do that?"
    hide co_pout
    show co_angry at left, pose_jump
    co "Yeah, {p=0.7}{i}yesterday.{/i}"
    hide co_angry 
    show co_pout at left
    you "Right{w=0.1}.{w=0.1}.{w=0.1}."
    "The days blur together."
    jump dumpster

label dumpster:
    $ renpy.stop_skipping()
    scene dumpster
    with fade
    play sound "audio/trashbag.mp3" volume 1.0
    "I watch as the trash bag hits the side of the dumpster and falls flat on the ground."
    ".{w=0.1}.{w=0.1}.{w=0.1}"
    "That's not right. {p} I should probably pick it back up and put it in properly."
    ".{w=0.1}.{w=0.1}.{w=0.1}"
    "Instead, I turn to go back inside-{w=0.5}"
    voice "Hello?"
    play sound "audio/shock.mp3" volume 0.4
    "{i} That voice. {/i}"
    "It'd been so long since I had last heard it, but I recognized it instantly."
    you "Love-?{p=0.7}You picked up."
    "For a second it was hard to breathe."
    you "You have no idea how much i've missed you. I'm so glad...{w=0.7} I'm so glad that you're finally back."
    "I realised that I'd gotten ahead of myself."
    you "You {w=0.3}{i}are{/i}{w=0.3} coming back, {w=0.6} right?"
    voice".{w=0.1}.{w=0.1}.{w=0.1}"
    voice "I need you to do something for me."
    "I blinked."
    "That was a first. {w=0.6}She'd never asked anything of me before."
    you "Of course, {w=0.2} anything.{w=0.4} I'll do anything.{w=0.6} What do you need?"
    voice "There are four people I want you to meet with by the end of the week.{p}It's the only way for me to come back."
    you "Who?"
    voice "First, a woman,{w=0.4} tall with pale skin."
    you "Isn't that a little vague?"
    you ".{w=0.1}.{w=0.1}."
    you "And?{w=0.7} Who else?"
    you ".{w=0.1}.{w=0.1}."
    you "Love?"
    scene black
    with fade
    play music "audio/lounge.mp3" fadein 2.0 loop volume 0.3
    jump selection
    
label selection:
    scene bar
    call screen selector with dissolve

label co_c:
    $ renpy.stop_skipping()
    scene bar1
    you "What's got you so distracted?"
    show co_worry at right, slide_fade_right
    co "It's nothing."
    hide co_worry
    show co_worrycontact at right
    you "Doesn't look like nothing.{w=0.5} This is the first time i've {i}ever{/i} seen you on your phone during a shift."
    hide co_worrycontact
    show co_sigh at right, pose_jump
    co "...{w=0.4}My dad's in the hospital."
    hide co_sigh
    show co_sigh2 at right
    you "Oh- Is he okay?{w=0.4}- Sorry,{w=0.2} that's a stupid question.. {w=0.4}How bad is it?{w=0.4} Did they call you in to go see him?"
    hide co_sigh2
    show co_worry at right, pose_jump
    co "Yeah.."
    hide co_worry
    show co_worrycontact at right
    "That's not a good sign."
    you "What're you doing here, then?{w=0.3} You should go see him."
    hide co_worrycontact 
    show co_sigh at right, pose_jump
    co "The hospital he's at is like an hour away, it'd be crazy expensive to take a cab.{w=0.5} I'd have to switch between three different buses and walk another half hour."
    show co_sigh at right, exit_slide_right
    menu:
        "Give her your car keys":
            you "You've got your driving license, right?"
            hide co_sigh
            show co_worry at right, slide_fade_right
            co "Yeah, but it's pretty useless without a car {i}to{/i} drive."
            hide co_worry
            show co_worrycontact at right
            "I handed her my car keys."
            hide co_worrycontact
            show co_seriously at right, pose_jump
            co "Seriously?{w=0.5} You're just giving me your car?"
            hide co_seriously
            show co_lipbite at right, pose_jump
            you "I'm not {i}giving{/i} it to you,{w=0.4} i'm just letting you borrow it."
            hide co_lipbite
            show co_worry at right, pose_jump
            co "What if I damage it?{w=0.3} I haven't driven in ages."
            hide co_worry
            show co_worrycontact at right
            you "I'll kill you if you do."
            hide co_worrycontact 
            show co_laugh at right, pose_jump
            co "Right, like {w=0.2}{i}you{/i}{w=0.2} could kill anything."
            hide co_laugh
            show co_laugh2 at right
            you "Are you trying to make me change my mind?"
            hide co_laugh2
            show co_biglaugh at right, pose_jump
            co "Sorry, you're a hard person {i}not{/i} to make fun of.{w=0.4} I'll take good care of it. Thank you."
            show co_biglaugh at right, exit_slide_right
            hide co_biglaugh
            $ drive = True
            jump selection
        "''I could drive you there.''":
            you "I could drive you there."
            hide co_sigh
            show co_seriously at right, slide_fade_right
            co "But-{w=0.3} who's gonna watch the bar?"
            show co_seriously at right, exit_slide_right
            you "Hey,{w=0.3} you."
            show eyes_me at left, slide_fade_left
            hide co_seriously
            eyes "Me?"
            hide eyes_me
            show eyes_me2 at left
            you "Yeah,{w=0.2} you.{w=0.5} You're hired, watch the bar."
            "She protested but I grabbed her arm, rushing her out of the bar."
            stop music fadeout 3.0
            jump car

label body_c:
    $ renpy.stop_skipping()
    if not drive:
        scene body_select
    else:
        scene body_select2
    you "Hey, {w=0.3}are you okay?"
    show body_doze at right, slide_fade_right
    body "M'fine..." 
    hide body_doze
    show body_doze2 at right
    you "You don't sound fine. {w=0.5}How much have you had to drink?"
    hide body_doze2 at right
    show body_evasive at right, pose_jump
    body "I dunno... {w=0.7}Never been great at math."
    show body_evasive at right, exit_slide_right
    play sound "audio/slide.mp3" volume 1.0
    "She reached for another bottle, but I slid it out of her reach."
    menu:
        "''You could seriously hurt yourself.''":
            you "That's enough. {w=0.3}You can barely sit up straight. {w=0.5}You could seriously hurt yourself."
            show body_eyecontact at right, slide_fade_right
            body "S{w=0.1}o{w=0.1}o{w=0.1}o{w=0.1}? {w=0.5}Lotsa guys are into that, yknow."
            hide body_eyecontact
            show body_eyecontact2 at right
            you "So,{w=0.3} those definitely aren't the type of guys whose attention you should care about."
            hide body_eyecontact2
            show body_sad at right, pose_jump
            body "You don't get it cuz you've never lived it.{w=0.5} {i}You'd{/i} care too if their money was the only thing keeping your lights on."
            hide body_sad
            show body_sad2 at right
            "She was right.{w=0.8}I didn't get it,{w=0.7} I had no idea what to say."
            hide body_sad2
            show body_eyecontact2 at right
            you "I'm sorry."
            hide body_eyecontact2 at right
            show body_doze at right, pose_jump
            body "It's finee,{w=0.5} it's a job I can do without thinking, and i'm not someone who likes to think too much.. {w=0.5}Anyway.. {w=0.7} Life's much funner when you don't think too much..{w=0.7} and just {w=1.0}do whatever.."
            hide body_doze
        "''What's got you drinking so heavily?''":
            you "What's got you drinking so heavily?"
            show body_evasive at right, slide_fade_right
            body "Work..{w=0.6} Break-up..{w=0.4} mix of both."
            hide body_evasive 
            show body_eyecontact2 at right
            you "Someone broke up with {i}you{/i}?"
            hide body_eyecontact2
            show body_eyecontact at right, pose_jump
            body "He got like super jealous of the guys from my job...{w=0.6} I told him I didn't have the money to quit, and he didn't either,{w=0.6} so he ended things."
            hide body_eyecontact
            show body_mad at right
            you "His loss.{w=0.9} You're a gorgeous girl,{w=0.5} i'm sure you'll find someone else even better than him in no time."
            hide body_mad
            show body_mad2 at right, pose_jump
            body "That's just it though."
            hide body_mad2
            show body_sad at right, pose_jump
            body "Why is that always it?{p} Why can't I be something more..{w=0.5} Why is everyone the same.."
            hide body_sad
    show bg black
    show body_passout at sway
    stop music fadeout 3.0
    "Her words slurred and she started to sway."
    hide body_passout
    show body_passout at right,fall_fade_out
    play sound "audio/catch.mp3"
    "I barely managed to catch her head before it crashed into the counter."
    jump flash_one

label flash_one:
    $ renpy.stop_skipping()
    $ day = 2
    scene black
    with fade
    show screen time_skip("4 Months Ago")
    pause 1.5
    play sound "audio/bump.mp3"
    "I was standing at the corner of the bar, staring blankly into my drink when she bumped into me."
    "Next thing I knew, we were both on the floor.{w=0.4} Drenched."
    scene spill
    with fade
    you "Whoa-{w=0.4} You okay?!"
    play music "audio/loveisintheair.mp3" fadein 5.0 volume 0.4
    ex "Pfffffffffffffft-"
    "She burst out laughing,{w=0.4} wobbling as she tried to get back up on her feet."
    you "Hey-{w=0.2} careful!"
    "I reached out instinctively,{w=0.3} worried that she would tip right back over."
    you "How much have you had to drink?"
    ex "Ehh.. {w=0.3}Who knows..{w=0.5} I didn't come here to count-{w=0.2} ruins the fun."
    you "You really shouldn't be so careless,{w=0.3} you could seriously hurt youself."
    ex "Have we met before?"
    you "I don't think so.."
    ex "Then why do you care?"
    "{i}Why did I care?{/i}"
    "There were probably at least 20 other girls there getting just as-{w=0.2} if not {w=0.2}{i}more{/i}{w=0.4} wasted. {p=0.5}But I couldn't care less about any of them."
    "But her.{w=0.5} Even like that-{w=0.3} wasted,{w=0.3} wobbling,{w=0.3} drenched with makeup streaming down her face.{p}{i}She was the most beautiful girl i'd ever seen.{/i}"
    "As I tried to steady her,{w=0.3} I felt my arms grow heavy.{w=0.5} I looked down.{p}She had passed out."
    scene black
    with fade
    stop music fadeout 5.0
    "...That was the first time we ever met,{w=0.7} though I doubt she even remembered it with how {w=0.7}{i}out of it{/i}{w=0.5} she was."
    play music "audio/lounge_slowed.mp3" fadein 2.0 volume 0.4
    jump selection

label hair_c:
    $ renpy.stop_skipping()
    scene bar2
    "I gestured towards the electric guitar on the ground beside him."
    you "Cool guitar,{w=0.4} did you just come back from a gig?"
    show hair_sigh at left, slide_fade_left
    hair "Naa{w=0.1}h{w=0.1}h, {w=0.3}I was supposed to play one tonight.{w=0.5} Crowd was a total no-show though,{w=0.5} so now i'm here."
    hide hair_sigh
    show hair_sigh at left, exit_slide_left
    hide hair_sigh
    menu:
        "''That sucks.''":
            show hair_sigh2 at left, slide_fade_left
            you "That sucks."
            hide hair_sigh2
            show hair_sigh at left, pose_jump
            hair "Yeah,{w=0.4} kinda does."
            hide hair_sigh
            show hair_sigh2 at left
            you "Don't let that make you quit though."
            hide hair_sigh2
            show hair_yeah at left, pose_jump
            hair "Naaaahhh dude,{w=0.4} don't worry.{w=0.4} That stupid gig was wayyy too small for a future superstar like me anyway. {w=0.5}I don't want my fans looking back on my history after I blow up seeing that I played in a dingy place like that."
            hide hair_yeah
            show hair_sigh2 at left
            you "{i}When{/i} you're a star?{w=0.5} Isn't it a bit early to think about that stuff?"
            hide hair_neutral2
            show hair_yeah at left, pose_jump
            hair "Naaaaaahhhhhhh dude,{w=0.4} when you've got ambitions like mine you've gotta plan ahead.{w=0.3} I don't just want regular-old-fame, I want super-fame.{w=0.4} I wanna tour the world,{w=0.2} sell out stadiums,{w=0.3} have fans screaming my name in {i}every{/i} city I hit, no exceptions."
            hair "Then,{w=0.3} right before I reach my peak,{w=0.5} i'll die."
            hide hair_yeah
            show hair_yeah2 at left
            play sound "audio/damn.mp3"
            you "What?{w=0.4} Why would you plan that?!"
            hide hair_yeah2
            show hair_grr at left
            hair "Every artist's life goes downhill after their peak, dude.{w=0.4} I wanna be remembered as a star,{w=0.2} forever.{w=0.2} Not some washed-up loser."
            hide hair_grr
        "''You suck.''":
            show hair_sigh2 at left, slide_fade_left
            you "Damn,{w=0.5} you must really suck."
            hide hair_grrr2
            show hair_grrr at left, pose_jump
            play sound "audio/damn.mp3"
            hair "What?"
            hide hair_grrr
            show hair_grrr2 at left
            you "I'm just saying.. Maybe people didn't come to see you play cause,{w=0.4} you know, {w=0.8}you suck."
            hide hair_grrr2
            show hair_grrr at left, pose_jump
            hair "You haven't even seen me play! {w=0.5}Are you just assuming I suck cause I can't see?!"
            hide hair_grrr
            show hair_grr2 at left
            you "You can't see?"
            hide hair_grr2
            show hair_grr at left, pose_jump
            play sound "audio/smack.mp3" volume 2.0
            hair "Dude, i'm blind! {w=0.5}You've known me since highschool,{w=0.3} there's no way you didn't know that."
            hide hair_grr
            show hair_sigh2 at left
            you "I just thought the 'sunglasses indoors' was a style thing,{w=0.4} you've never really dressed normal."
            hide hair_sigh2
            show hair_grr2 at left
            hair "..."
            you "In a {i}good{/i} way!{w=0.5} I think it's awesome,{w=0.5} you're awesome!"
            hide hair_grr2
            show hair_yeah at left, pose_jump
            play sound "audio/sparkle.mp3"
            hair "..{w=0.3}Damn right I am."
            hide hair_yeah
    show hair_sigh at left, pose_jump
    hair "Anyway, enough about me.{w=0.5} How've {i}you{/i} been,{w=0.2} dude?"
    hide hair_sigh
    show hair_sigh2 at left
    play sound "audio/damn.mp3"
    you "..{w=0.3}Me?"
    hide hair_sigh2
    show hair_damn at left, pose_jump
    stop music fadeout 5.0 
    hair "Yeah,{w=0.3} You've been acting kinda off since..{w=0.5} you know..{w=0.5} your girl-{w=0.2} ex-.. {w=0.3} -Thought maybe I should check in."
    hide hair_damn
    show hair_damn2 at left
    you "...{w}How about a drink?"
    hide hair_damn2
    show hair_grrr at left, pose_jump
    play sound "audio/smack.mp3" volume 2.0
    hair "Jeez, dude.{w=0.5} That bad?{p} Sure, i'll drink with you."
    jump flash_two

label flash_two:
    $ renpy.stop_skipping()
    $ day = 3
    scene black
    with fade
    show screen time_skip("2 Weeks Ago")
    pause 1.5
    "The bar was quiet,{w=0.3} mostly empty with the exception of a few older regulars murmuring about some incident on the News.{w=0.4} I wasn't paying attention. {p}That is, {w=0.4}until the screen flashed the victim's faces."
    play music "audio/grief.mp3" fadein 5.0 volume 0.3
    show news at fade_in
    "I focused on the picture on the right. {w=0.4}It was her, {w=0.6}just as beautiful as the day she left.{w=0.9} My chest lifted with a flicker of relief,{w=0.5} it felt so good to see her again, even if it was only in a picture."
    "And then it hit me-{w=0.4} the horrifying reality.{w=0.8} The words from the anchor finally sank in.{w=0.4} The names.{w=0.6} The incident.{w=0.4} The victims."
    "She wasn't just on the screen... {p}She was dead.{p}She was never coming back."
    "{i}No.{w=0.8} No, that can't be her.{w=0.8} She's not dead.{w=0.4} She can't be.{/i}"
    scene black
    with fade
    "My brain refused to accept it, no matter how hard I tried.{w=0.9} I kept staring,{w=0.3} willing the image to change,{w=0.4} to be wrong,{w=0.4}or better yet, to be someone else entirely{w}, but it never did."
    stop music fadeout 5.0
    jump selection

label hands_c:
    $ renpy.stop_skipping()
    scene hands_select
    you ".{w=0.2}.{w=0.2}."
    show hands_sorry at left, slide_fade_left
    hands "Sorry, {w=0.4}can I help you?"
    hide hands_sorry
    show hands_sorry2 at left
    you "You've got moles on your hands."
    hide hands_sorry2
    show hands_ugly at left, pose_jump
    hands "Oh, those.{w=0.4} I've got them pretty much everywhere.{w=0.4} They're kind of ugly,{w=0.5} arent they?"
    hide hands_ugly
    show hands_shy2 at left
    you "They're beautiful."
    hide hands_shy2
    show hands_shy at left, pose_jump
    hands "Really?{w=0.7} I've only ever gotten made fun of for them{w=0.5}...Actually, i've only ever gotten made fun of.{w=0.3} Period."
    hide hands_shy
    show hands_sweat at left, pose_jump
    hands "Wait-{w=0.5} Are you making fun of me?"
    hide hands_sweat
    show hands_ugly at left, pose_jump
    hands "Ugh- I should've known!"
    show hands_ugly at left, exit_slide_left
    menu:
        "''They remind me of...''":
            pass
        "''Someone I miss...''":
            pass
    "I put her hands in mine."
    show hands_shy2 at left, slide_fade_left
    you "How about I buy you a drink?"
    jump flash_three

label flash_three:
    $ renpy.stop_skipping()
    scene black
    with fade
    show screen time_skip("46 Days Ago")
    pause 1.5
    you "Love, please.{w=0.4} Just talk to me. {w=0.5}Tell me this isn't over."
    scene breakup
    with dissolve
    ex "..{w=0.3}You deserve to be with someone who loves you as much as you love them."
    you "But we were- {w=0.5}I don't understand.{w=0.8} You don't love me?"
    "Silence."
    show closeup at fade_in
    ex "I don't think I ever did."
    scene black
    with fade
    pause
    jump murder

label murder:
    scene murder
    play sound "audio/breathing.mp3" loop volume 0.3
    call screen eyes_c with dissolve

label car:
    $ renpy.stop_skipping()
    scene black
    with dissolve
    play sound "audio/car_start.mp3" fadein 0.3 volume 0.5
    pause 1.0
    scene car
    with fade
    play music "audio/sunrise.mp3" fadein 1.5 loop volume 0.5
    co "You really didn't have to do this,{w=0.4} I could've figured something out."
    stop sound fadeout 0.5
    you "It's fine.{w=0.9} Besides, I owe you."
    co "'Owe' me?{w=0.5} For what?"
    you "I missed over a week of shifts and somehow didn't get fired.{w=0.4} You could've snitched, but you worked all those shifts alone instead."
    co "It was easier than asking you to come in...{w=0.7} No offense,{w=0.3} but you've been super hard to talk to ever since.."
    co "Sorry for bringing it up-{w=0.4} I know it's not your fault,{w=0.3} I just kinda missed talking to you."
    you "It's fine,{w=0.7} it's all I think about anyway."
    co "Have you tried talking to anyone about it?"
    you "You mean like a therapist?"
    co "Not necessarily,{w=0.3} just like, anyone.{w=0.5} Talking's always made {i}me{/i} feel a bit better."
    you "I don't have anyone to talk to."
    co "Hello?{w=0.9} You could talk to me!"
    you "But-{w=0.6} You're gonna think i'm crazy."
    co "I {i}already{/i} think you're crazy!{w=0.8} Remember that time you laced our science teacher's coffee with laxatives cause you wanted a test to be postponed?"
    you "That was 8 years ago,{w=0.3} and it was {i}your{/i} idea!"
    co "I was obviously joking!"
    "I pulled into a parking space and stopped the car."
    you "Do you need me to come with you?"
    co "Thanks, but my family's pretty judgemental. They'd read too much into it."
    you "I don't care,{w=0.5} I get judged all the time."
    co "Seriously,{w=0.3} i'll be fine."
    you "Okay.{w=0.4} I'm waiting out here in case you change your mind."
    scene black
    with fade
    "I stayed parked where I was."
    "For the first time in ages,{w=0.7} I didn't think about {i}her{/i}."
    "Instead, I thought about all the trouble {w=0.2}she{w=0.2} went through for me.{w=0.6} All those shifts, when she was pobably going through her own stuff,{w=0.7} {i}and{/i} she never expected me to pay her back."
    "By the time she finally came back,{w=0.3} the sun had begun to rise."
    scene sunrise
    with fade
    co "Have you been sitting up here the whole time?"
    you "No,{w=0.5} I just wanted to get a better view of the sunrise."
    you "...{w=0.4}They were her favorite thing to watch."
    co "You're finally gonna talk about it?"
    you "You said you already think i'm crazy.{w=0.4} I've got nothing to lose."
    co "I could still think you're crazy{w=0.4}-er"
    you "..."
    co "Kidding,{w=0.4} go on."
    you "I know she's dead."
    you "But I still-.{w=0.9} I was still so sure that I heard her voice today."
    co "That doesn't make you crazy,{w=0.4} grief can do crazy things to your brain.{w=0.3} It's normal"
    you "It's not normal to grieve someone who never even cared about you."
    co "Why would you say that?{w=0.3} I'm sure she-"
    you "Before she left, she looked me straight in the eyes and told me she didn't think she {i}ever{/i} loved me."
    co "What if she was lying so it'd hurt you less when she left."
    you "She was never able to look {i}anyone{/i} in the eye when she lied."
    co "Okay, whatever.{w=0.7} Maybe she really didn't love you,{w=0.4} but what does that change?"
    co "Her feelings for you don't cancel out yours."
    co "My dad's never liked me,{w=0.8} but I was still scared half to death when I got that call."
    you "Right-{w=0.2} your dad.{w=0.4} I totally forgot to ask,{w=0.4} how is he?"
    co "He's fine,{w=0.5} the guy's basically unkillable."
    you "Unkillable?{w=0.4} Has this happened before?"
    co "He likes to scare us every once in a while,{w=0.4} last time it was cancer."
    you "and he survived that?"
    co "Unkillable."
    you "Well, now you've got me secured as your ride incase it happens again."
    co "You do know we can just hang out,{w=0.5} right?"
    you "Huh?"
    co "My dad doesn't need to go to the hospital for us to hang out, we can just{w=0.4} hang out.{w=0.9} If you want to."
    you "...{w=0.8}I'd like that."
    $ persistent.last_ending = 2
    $ persistent.endings_seen["2"] = True
    window hide
    if not persistent.credits_seen:
        if persistent.endings_seen["1"] and persistent.endings_seen["2"]:
            show text "{size=40}Ending 2/2{/size}" as end_small at Position(xalign=0.05, yalign=0.05), fade_in
        elif persistent.endings_seen["1"] or persistent.endings_seen["2"]:
            show text "{size=40}Ending 1/2{/size}" as end_small at Position(xalign=0.05, yalign=0.05), fade_in
    pause 0.5
    show text "{size=80}''Moving On''{/size}" as end_big at Position(xalign=0.05, yalign=0.10), fade_in 
    pause
    jump ending

label reconnection:
    $ renpy.stop_skipping()
    stop sound
    scene black 
    pause 1.0
    play sound "audio/stab.mp3" volume 0.3
    pause
    play music "audio/anhedonia.mp3" fadein 0.5 loop volume 0.5
    show delusion_ex at fade_in
    show menu_shader
    "Love, {w}you finally came back."
    show reality at fade_in
    $ persistent.last_ending = 1
    $ persistent.endings_seen["1"] = True
    window hide
    pause
    if not persistent.credits_seen:
        if persistent.endings_seen["1"] and persistent.endings_seen["2"]:
            show text "{size=40}Ending 2/2{/size}" as end_small at Position(xalign=0.05, yalign=0.05), fade_in 
        elif persistent.endings_seen["1"] or persistent.endings_seen["2"]:
            show text "{size=40}Ending 1/2{/size}" as end_small at Position(xalign=0.05, yalign=0.05), fade_in
    pause 0.5
    show text "{size=80}''Reconnection''{/size}" as end_big at Position(xalign=0.05, yalign=0.10), fade_in      
    pause
    jump ending

label ending:
    hide screen eyes_c
    hide screen selector
    scene black
    with fade
    if all(persistent.endings_seen.values()):
        jump credits
    return


label credits:
    $ persistent.credits_seen = True 
    $ renpy.stop_skipping()
    scene black
    show text (
        "{size=40}What I Would Do\n"
        "{size=60}4 You{/size}\n\n\n"

        "Written by Kyfbe\n\n"
        "Art by Kyfbe\n\n"
        "Developed using Ren'Py by Kyfbe\n\n\n"
        "Special thanks to:\n\n"
        "Alymakesstuff - Forced me to make this game\n\n"
        "'Oops, i'm innocent!' - The first game I ever worked on with Alymakessstuff\n\n"
        "Everyone who followed and supported the development of this game on Instagram - @kyfb.e\n\n"
        "Storyboard @Hackclub\n\n\n"

        "Thanks for playing!"
    ) at credits_scroll
    pause 16.0


    return