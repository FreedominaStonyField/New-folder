# Single-location dating sim template (no art, cafe-only).
# Five gated choices, two love interests (Kai, Arin), three stats.

define p = Character("[mc_name]", color="#c8ffc8")
define k = Character("Kai", color="#8ec4ff")
define r = Character("Arin", color="#ffb3c1")

default mc_name = "Alex"
default confidence = 5
default charm = 5
default empathy = 5
default kai_affection = 0
default arin_affection = 0
default lock_5a = False
default branch_4a = False  # True when Choice 2A is taken, guiding Choice 4.


label start:
    scene bg room
    $ mc_name = renpy.input("What's your name?", length=20).strip() or "Alex"
    "A single evening in one cafe. Two people to know. Five decisions."
    jump choice_1


# Choice 1: Why meet?
label choice_1:
    menu:
        "A. I was confident you'd both be fascinating. (+1 Confidence, -1 Empathy, +1 Arin)":
            $ confidence += 1
            $ empathy -= 1
            $ arin_affection += 1
            $ branch_4a = False  # Unlocks Choice 2B path.
        "B. I wanted to understand what makes you tick. (-1 Confidence, +1 Empathy, +1 Kai)":
            $ confidence -= 1
            $ empathy += 1
            $ kai_affection += 1
            $ branch_4a = True  # Unlocks Choice 2A path.
    jump choice_2


# Choice 2: Kai's research topic (gated by Choice 1).
label choice_2:
    if branch_4a:
        menu:
            "A. Listen quietly and offer a thoughtful reflection. (+2 Empathy, +1 Kai, -1 Arin)":
                $ empathy += 2
                $ kai_affection += 1
                $ arin_affection -= 1
                $ branch_4a = True  # Confirms Choice 4A path.
    else:
        menu:
            "B. Change the subject immediately with a clever joke. (+2 Charm, -1 Empathy, +1 Arin)":
                $ charm += 2
                $ empathy -= 1
                $ arin_affection += 1
                $ branch_4a = False  # Confirms Choice 4B path.
    jump choice_3


# Choice 3: Arin's bold comment.
label choice_3:
    menu:
        "A. Match her energy with an equally bold, flirtatious reply. (+1 Confidence, +1 Charm, +1 Arin)":
            $ confidence += 1
            $ charm += 1
            $ arin_affection += 1
            $ lock_5a = True  # Locks Choice 5A.
        "B. Gently express you prefer to keep things professional. (-1 Charm, +1 Empathy, +1 Kai)":
            $ charm -= 1
            $ empathy += 1
            $ kai_affection += 1
            $ lock_5a = False  # Unlocks Choice 5A.
    jump choice_4


# Choice 4: Defend after a messed-up order (branch-specific).
label choice_4:
    if branch_4a:
        menu:
            "A. Defend Kai, citing his feelings being hurt. (+1 Empathy, +2 Kai)":
                $ empathy += 1
                $ kai_affection += 2
    else:
        menu:
            "B. Defend Arin, showing off your negotiation skills. (+1 Charm, +2 Arin)":
                $ charm += 1
                $ arin_affection += 2
    jump choice_5


# Choice 5: Final invitation and endings.
label choice_5:
    menu:
        "A. Accept Kai's low-key offer to share notes later. (Kai ending check)" if not lock_5a:
            jump ending_check_kai
        "B. Accept Arin's invitation to a noisy party. (Arin ending check)":
            jump ending_check_arin


label ending_check_kai:
    if kai_affection > 3 and empathy > 5:
        jump ending_kai_success
    else:
        jump ending_kai_fail


label ending_check_arin:
    if arin_affection > 3 and (confidence > 5 or charm > 5):
        jump ending_arin_success
    else:
        jump ending_arin_fail


label ending_kai_success:
    "Kai lingers after closing, relieved someone finally listened. A second meetup feels natural."
    return


label ending_kai_fail:
    "Kai closes his notebook early. He thanks you politely but leaves without plans."
    return


label ending_arin_success:
    "Arin grins, slips you her number, and drags you toward the noise with easy confidence."
    return


label ending_arin_fail:
    "Arin shrugs, deciding the night needs louder company than yours. The invite evaporates."
    return
