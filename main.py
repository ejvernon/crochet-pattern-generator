from dataclasses import dataclass
from bakery import assert_equal
from drafter import *

set_website_title("Crochet Pattern Generator")
set_website_style("brutal")
set_site_information(
    author="Emma Vernon",
    description="Allow user to input crochet pattern details & recieve a generated crochet pattern",
    sources="Thanks to Cisc 1""6 Blockpy, Drafter and ChatGPT",
    planning=["plan.pdf", "design.pdf","LLM_Conversation1 (1).pdf",
              "CS1 Final Project 3_Feedback(1)(1).pdf",
             "Update.pdf],
    links=["https://github.com/ejvernon/crochet-Pattern-generator/tree/main"]
    )
hide_debug_information()
set_website_framed(False)
add_website_css("""

button {
background-color: mistyrose;
margin:10 px;
padding: 10 px; }

body {
  background-color:  mistyrose;
  font-size: 26 px;
  font-weight: bold; }

#drafter-body-- {
  background-color: ivory }
""")

@dataclass
class CrochetInstructions:
    """
    Instructions for a row in the crochet pattern
    Attributes:
        row (str): the row number (inputted from textbox)
        complete_row_instructions (str): the instructions
            associated with the row
    """
    row: str
    complete_row_instructions: str

@dataclass
class SafetyEyes:
    """
    The breakdown of what safety eyes were used and where
    in the project if used
    Attributes:
        size (str): what size the eyes are in mm (textbox)
        row (str): what row the eyes were added to (textbox)
        has_safety_eyes (bool): if safety eyes were used in the project
    """
    size: str
    row: str
    has_safety_eyes: bool

@dataclass
class SpecialInstructions:
    """
    Describes additional detail of safety eyes and stuffing
    if used for the Pattern
    Attributes:
        safety_eyes(Safety_Eyes): the details relating to safety eyes
        stuffing (bool): determines whether stuffing was used
    """
    safety_eyes: SafetyEyes
    stuffing: bool

@dataclass
class PatternDetails:
    """
    Describes details about how the pattern was made
    Attributes:
        hook_size(str): what size hook was used (mm) (textbox)
        yarn_brand (str): the brand of yarn used
        yarn_type (str): what kind of yarn was used
    """
    hook_size: str
    yarn_brand: str
    yarn_type: str

@dataclass
class State:
    """
    The state of the code crochet pattern generator
    Attributes:
        total_instructions (list[CrochetInstructions]): 
            list of CrochetInstruction objects representing the rows in the pattern
        current_row (str): row the user last added
        special_instructions(SpecialInstructions): the additional details for the pattern
        pattern_details(PatternDetails): the pattern details for the pattern
    """
    total_instructions: list[CrochetInstructions]
    current_row: int
    special_instructions: SpecialInstructions
    pattern_details: PatternDetails

initial_test_state = State([],
                           0,
                           SpecialInstructions(SafetyEyes("","",False),False),
                           PatternDetails("","",""))


@route
def index(state:State)->Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    Args:
        state (State): current state of application
    Returns:   
        rendered main page
    """
    return Page(state,[
        Header("Crochet Pattern Builder"),
        "What Would You Like To Do?\n",
        Button("Add a Row","stitch_instructions"),
        Button("Update a Row","update_instructions"),
        Button("Delete a Row","delete_instructions"),
        Button("Insert Pattern Info","pattern_info"),
        Button("Insert Additional Instructions","additional_instructions"),
        Button("View Generated Instructions","final_crochet_instructions")
        ])

#initial version of index
assert_equal(index(initial_test_state),
             Page(initial_test_state,
                  [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

#index with content
assert_equal(index(State([CrochetInstructions("1","1 sc, 1 inc, repeat around")],
                         1, SpecialInstructions(SafetyEyes("8", "4", True), True),
                         PatternDetails("","",""))),
             Page(State([CrochetInstructions("1","1 sc, 1 inc, repeat around")],
                        1,
                        SpecialInstructions(SafetyEyes("8","4",True),True),
                        PatternDetails("","","")),
                  [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))




@route
def save_stitch_instructions(state:State, row:str,instructions:str)->Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    after saving new stitch instructions
    Args:
        state (State): current state of application
        row (str): row number
        instructions (str): the instructions for the row
    Returns:   
        rendered main page
    """
    if row != "":
        row_instructions = CrochetInstructions(row,instructions)
        state.total_instructions.append(row_instructions)
        state.current_row = int(row)
    return index(state)

#updated state with save_stitch_instructions
assert_equal(save_stitch_instructions(State([],
                                            0,
                                            SpecialInstructions(SafetyEyes("","",False),False),
                                            PatternDetails("","","")),"1","1 sc 1 inc"),
             Page(State([CrochetInstructions("1","1 sc 1 inc")],
                        1,
                        SpecialInstructions(SafetyEyes("","",False),False),
                        PatternDetails("","","")),
                  [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))


@route
def stitch_instructions(state:State)->Page:
    """
    Displays the stitch instruction page where 
    user inputs the row instructions
    Args:
        state (State): current state of application
    Returns:   
        rendered stitch_instruction page
    """
    return Page(state,[
        Header("Input Row/Stitch Details"),
        "What Row Are You Working On?\n",
        TextBox("row"),
        "\nType This Row's Instructions:\n",
        TextBox("instructions"),
        Button("Save","save_stitch_instructions"),
        Button("Back","index")
         ])

#initial stitch_instructions
assert_equal(stitch_instructions(initial_test_state),
    Page(initial_test_state,[
        Header("Input Row/Stitch Details"),
        "What Row Are You Working On?\n",
        TextBox("row"),
        "\nType This Row's Instructions:\n",
        TextBox("instructions"),
        Button("Save", "save_stitch_instructions"),
        Button("Back","index")
         ]))


@route
def save_additional_instructions(state:State, safety_eyes:bool, safety_eye_insert:str,
                                 safety_eye_size:str, stuffing:bool)-> Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    after saving additional instructions (special instructions)
    Args:
        state (State): current state of application
        safety_eyes (bool): whether the user used safety eyes or not
        safety_eye_insert (str): row the user added safety eyes
        safety_eye_size (str): size of the safety eyes added
        stuffing (bool): whether the user stuffed project
    Returns:   
        rendered main page
    """
    additional_details = SpecialInstructions(SafetyEyes("","",False),False)
    if safety_eyes:
        additional_details.safety_eyes.has_safety_eyes = True
        additional_details.safety_eyes.size = safety_eye_size
        additional_details.safety_eyes.row = safety_eye_insert
    if stuffing:
        additional_details.stuffing = True
    state.special_instructions = additional_details
    return index(state)

#Has safety eyes test
assert_equal(save_additional_instructions(State([],
                                                0,
                                                SpecialInstructions(SafetyEyes("","",False),False),
                                                PatternDetails("","","")),True,"8","4",False),
                                          Page(State([],
                       0,
                       SpecialInstructions(SafetyEyes("4","8",True),False),
                       PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

#Has stuffing test
assert_equal(save_additional_instructions(State([],
                                                0,
                                                SpecialInstructions(SafetyEyes("","",False),False),
                                                PatternDetails("","",""))
                                          ,False,"","",True),
            Page(State([],
                       0,
                       SpecialInstructions(SafetyEyes("","",False),True),
                       PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))



@route
def additional_instructions(state:State)->Page:
    """
    Displays the additional_instructions page
    Args:
        state (State): current state of application
    Returns:   
        rendered additional_instructions page
     """
    return Page(state,[Header("Input Any Additional Details"),
        "Did You Use Safety Eyes? (Click Checkbox If Yes, Leave Unchecked If No)\n",
        CheckBox("safety_eyes"),
        "\nInput Safety Eye Size In mm (Leave Blank If Not Used)\n",
        TextBox("safety_eye_size"),
        "\nWhat Row Did You Add Your Eyes? (Leave Blank If Not Used)\n",
        TextBox("safety_eye_insert"),
        "\nDid You Stuff Your Project? (Click Checkbox If Yes, Leave Unchecked If No)\n",
        CheckBox("stuffing"), "\n",
        Button("Save","save_additional_instructions"),
        Button("Back","index")
         ])

#initial additional_instructions
assert_equal(additional_instructions(State([],
                                           0,
                                           SpecialInstructions(SafetyEyes("","",False),False),
                                           PatternDetails("","",""))),
    Page(State([],
               0,
               SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
        [Header("Input Any Additional Details"),
        "Did You Use Safety Eyes? (Click Checkbox If Yes, Leave Unchecked If No)\n",
        CheckBox("safety_eyes"),
        "\nInput Safety Eye Size In mm (Leave Blank If Not Used)\n",
        TextBox("safety_eye_size"),
        "\nWhat Row Did You Add Your Eyes? (Leave Blank If Not Used)\n",
        TextBox("safety_eye_insert"),
        "\nDid You Stuff Your Project? (Click Checkbox If Yes, Leave Unchecked If No)\n",
        CheckBox("stuffing"), "\n",
        Button("Save","save_additional_instructions"),
        Button("Back","index")
         ]))

@route
def save_pattern_info(state:State, hook_size:str, yarn_brand:str, yarn_type:str)->Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    after saving pattern details
    Args:
        state (State): current state of application
        hook_size(str): size of hook
        yarn_brand(str): brand name of yarn used
        yarn_type(str): Type of yarn used
    Returns:   
        rendered main page
    """
    pattern = PatternDetails(hook_size,yarn_brand,yarn_type)
    state.pattern_details = pattern
    return index(state)

#update save_pattern_info
assert_equal(save_pattern_info(State([],
                                     0,
                                     SpecialInstructions(SafetyEyes("","",False),False),
                                     PatternDetails("","",""))
                                ,"7","Yarnsmiths","Chenille Chunky"),
        Page(State([],
                   0,
            SpecialInstructions(SafetyEyes("","",False),False),
                   PatternDetails("7","Yarnsmiths","Chenille Chunky")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

@route
def pattern_info(state:State)->Page:
    """
    Displays the pattern_info page
    Args:
        state (State): current state of application
    Returns:
        rendered pattern_info page
    """
    return Page(state,[
        Header("Input Pattern Details"),
        "Hook Size (mm)\n",
        TextBox("hook_size"),
        "\nYarn Brand\n",
        TextBox("yarn_brand"),
        "\nYarn Name\n",
        TextBox("yarn_type"),
        Button("Save","save_pattern_info"),
        Button("Back","index")
         ])

#initial pattern_info
assert_equal(pattern_info(initial_test_state),
    Page(initial_test_state,
        [Header("Input Pattern Details"),
        "Hook Size (mm)\n",
        TextBox("hook_size"),
        "\nYarn Brand\n",
        TextBox("yarn_brand"),
        "\nYarn Name\n",
        TextBox("yarn_type"),
        Button("Save","save_pattern_info"),
        Button("Back","index")]))



def final_additional_details(state:State)->str:
    """
    parses the SpecialInstructions and converts into a string
    Args:
        state(State): current state of application
    Returns: 
        str: The added instructions converted to a string
    """
    final = ""
    if (state.special_instructions.safety_eyes.has_safety_eyes and
        state.special_instructions.stuffing):
        final=("Place "+str(state.special_instructions.safety_eyes.size)+
               "mm "+"Safety Eyes in Row "+str(state.special_instructions.safety_eyes.row)+
               "\n"+"Stuff Project")
    elif (state.special_instructions.safety_eyes.has_safety_eyes
          and state.special_instructions.stuffing is False):
        final=("Place "+str(state.special_instructions.safety_eyes.size)+
               "mm "+"Safety Eyes in Row "+
               str(state.special_instructions.safety_eyes.row))
    elif (state.special_instructions.safety_eyes.has_safety_eyes is False
          and state.special_instructions.stuffing):
        final=str("Stuff Project")
    else:
        final=""
    return final

#final_additional_details test 1: Eyes & Stuffing
assert_equal(final_additional_details(State([],
                                            0,
                                            SpecialInstructions(SafetyEyes("8","4",True),True),
                                            PatternDetails("","","")))
                                            ,"Place 8mm Safety Eyes in Row 4 \n Stuff Project")
#final_additional_details test 2: Eyes & No Stuffing
assert_equal(final_additional_details(State([],
                                            0,
                                            SpecialInstructions(SafetyEyes("8","4",True),False),
                                            PatternDetails("","",""))),
                                            "Place 8mm Safety Eyes in Row 4")
#final_additional_details test 3: No Eyes but Stuffing
assert_equal(final_additional_details(State([],
                                            0,
                                            SpecialInstructions(SafetyEyes("","",False),True),
                                            PatternDetails("","",""))),
                                            "Stuff Project")
#final_additional_details test 4: No Eyes or Stuffing
assert_equal(final_additional_details(State([],
                                            0,
                                            SpecialInstructions(SafetyEyes("","",False),False),
                                            PatternDetails("","",""))),
                                            "")


def final_pattern_details(state:State)->str:
    """
    parses the PatternDetails and converts into a string
    Args:
        state(State): current state of application
    Returns: 
        str: The PatternDetails converted stro a string
    """
    final = ""
    if state.pattern_details.hook_size != "":
        final = "Hook size: " + str(state.pattern_details.hook_size) + " mm"
    if state.pattern_details.yarn_type != "" or state.pattern_details.yarn_brand != "":
        final = (final + " " + "\n" + " Yarn Used: " +
                 state.pattern_details.yarn_brand + " "
                 + state.pattern_details.yarn_type)
    return final

#final_Pattern_details test 1:
    #Hook Size & Yarn Type & Yarn Name
assert_equal(final_pattern_details(State([],
                                         0,
                                         SpecialInstructions(SafetyEyes("","",False),False),
                                         PatternDetails("7","Yarnsmiths","Chenille Chunky"))),
                                         "Hook Size: 7 mm \n Yarn Used: Yarnsmiths Chenille Chunky")

#final_pattern_details test 2: Yarn Type & Yarn Name
assert_equal(final_pattern_details(State([],
                                         0,
                                         SpecialInstructions(SafetyEyes("","",False),False),
                                         PatternDetails("","Yarnsmiths","Chenille Chunky"))),
                                    "Yarn Used: Yarnsmiths Chenille Chunky")

#final_Pattern_details test 3: Hook Size & Yarn Yype
assert_equal(final_pattern_details(State([],
                                         0,
                                         SpecialInstructions(SafetyEyes("","",False),False),
                                         PatternDetails("7","","Chenille Chunky"))),
                                     "Hook Size: 7 mm \n Yarn Used:  Chenille Chunky")

#final_Pattern_details test 4: Hook Size & Yarn Name
assert_equal(final_pattern_details(State([],
                                         0,
                                         SpecialInstructions(SafetyEyes("","",False),False),
                                         PatternDetails("7","Yarnsmiths",""))),
                                     "Hook Size: 7 mm \n Yarn Used: Yarnsmiths ")

#final_Pattern_details test 5: No Additional Details
assert_equal(final_pattern_details(State([],
                                         0,
                                         SpecialInstructions(SafetyEyes("","",False),False),
                                         PatternDetails("","",""))),"")


def final_instructions(state:State)->str:
    """
    parses the CrochetInstructions and converts stro a string
    Args:
        state(State): current state of application
    Returns: 
        str: The CrochetInstructions converted to a string
    """
    total = ""
    for instructions in state.total_instructions:
        total = (total + "Row " + str(instructions.row) + ": " +
                 instructions.complete_row_instructions + "\n")
    return total

crochet_instructions_test1 = State([CrochetInstructions("1","6 sc in mr"),
                                    CrochetInstructions("2","6 inc"),
                                    CrochetInstructions("3","1 inc, 1 sc")],
                                   0,
                                   SpecialInstructions(SafetyEyes("","",False),False),
                                   PatternDetails("","",""))

crochet_instructions_test2 = State([CrochetInstructions("1","6 sc in mr"),
                                    CrochetInstructions("2","6 inc")],
                                   0,
                                   SpecialInstructions(SafetyEyes("","",False),False),
                                   PatternDetails("","",""))

crochet_instructions_test3 = State([CrochetInstructions("1","6 sc in mr")],
                                   0,
                                   SpecialInstructions(SafetyEyes("","",False),False),
                                   PatternDetails("","",""))

crochet_instructions_test4 = State([],
                                   0,
                                   SpecialInstructions(SafetyEyes("","",False),False),
                                   PatternDetails("","",""))

#final_instructions test 1
assert_equal(final_instructions(crochet_instructions_test1),
             "Row 1: 6 sc in mr\nRow 2: 6 inc\nRow 3: 1 inc, 1 sc\n")

#final_instructions test 2
assert_equal(final_instructions(crochet_instructions_test2),
             "Row 1: 6 sc in mr\nRow 2: 6 inc\n")

#final_instructions test 3
assert_equal(final_instructions(crochet_instructions_test3),
             "Row 1: 6 sc in mr\n")

#final_instructions test 4
assert_equal(final_instructions(crochet_instructions_test4),
             "")

@route
def final_crochet_instructions(state:State)->Page:
    """
    Displays the generated final crochet instructions page 
        with the generated instructions from the user's inputs 
    Args:
        state(State): current state of application
    Returns: 
        Page: rendered generated final crochet instructions
    """
    final = ""
    final = (final_pattern_details(state) + "\n" +
             final_additional_details(state) + "\n" +
             final_instructions(state))
    return Page(state, [
        Header("Final Crochet Pattern"),
        final,
        Button("Back","index"),
        Download("Download Final Pattern","pattern.txt",final)])

final_instructions_test1 = State([CrochetInstructions("1","6 sc in mr")],
                                 0, SpecialInstructions(SafetyEyes("","",False),False),
                                 PatternDetails("7","Yarnsmiths","Chenille Chunky"))

final_instructions_test2 = State([CrochetInstructions("1","6 sc in mr")],
                                 0, SpecialInstructions(SafetyEyes("8","4",True),True),
                                 PatternDetails("","",""))

final_instructions_test3 = State([CrochetInstructions("1","6 sc in mr")], 0,
                                 SpecialInstructions(SafetyEyes("8","4",True),True),
                                 PatternDetails("7","Yarnsmiths","Chenille Chunky"))

final_instructions_test4 = State([], 0,
                                 SpecialInstructions(SafetyEyes("","",False),False),
                                 PatternDetails("","",""))

#Row & Pattern Details
assert_equal(final_crochet_instructions(final_instructions_test1),
             Page(final_instructions_test1, [
                 Header("Final Crochet Pattern"),
                 "Hook Size: 7 mm \n Yarn Used: Yarnsmiths Chenille Chunky\nRow 1: 6 sc in mr\n",
                 Button("Back","index"),
                 Download("Download Final Pattern", "pattern.txt",
                          "Hook Size: 7 mm \n Yarn Used: Yarnsmiths Chenille Chunky\nRow 1: 6 sc in mr\n")
                 ]))
#Row & Special Instructions
assert_equal(final_crochet_instructions(
    final_instructions_test2),
             Page(final_instructions_test2, [
                 Header("Final Crochet Pattern"),
                 "Place 8mm Safety Eyes in Row 4\nStuff Project\nRow 1: 6 sc in mr\n",
                 Button("Back","index"),
                 Download("Download Final Pattern", "pattern.txt",
                          "Place 8mm Safety Eyes in Row 4\nStuff Project\nRow 1: 6 sc in mr\n")
                 ]))

#Row, Special Instructions & Pattern details
assert_equal(final_crochet_instructions(final_instructions_test3),
             Page(final_instructions_test3, [
                 Header("Final Crochet Pattern"),
                 "Hook Size: 7 mm \n Yarn Used: Yarnsmiths Chenille Chunky\n" +
                 "Place 8mm Safety Eyes in Row 4\nStuff Project\nRow 1: 6 sc in mr\n",
                 Button("Back","index"),
                 Download("Download Final Pattern", "pattern.txt",
                          "Hook Size: 7 mm \n Yarn Used: Yarnsmiths Chenille Chunky\n" +
                 "Place 8mm Safety Eyes in Row 4\nStuff Project\nRow 1: 6 sc in mr\n")
                 ]))
#No inputs
assert_equal(final_crochet_instructions(final_instructions_test4),
             Page(final_instructions_test4, [
                 Header("Final Crochet Pattern"),
                 "",
                 Button("Back","index"),
                 Download("Download Final Pattern", "pattern.txt", "")
                 ]))

@route
def save_update(state:State, row:str,instructions:str)->Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    after saving updated row details
    Args:
        state (State): current state of application
        row (str): row the user wants to update
        instructions (str): the instructions the user is
            replacing the old instructions with
    Returns:   
        rendered main page
    """
    for instruction in state.total_instructions:
        if row == instruction.row:
            instruction.complete_row_instructions = instructions
    return index(state)

#Update A Row
assert_equal(save_update(State([CrochetInstructions("1","1 sc")],
                               1,
                               SpecialInstructions(SafetyEyes("","",False),False),
                               PatternDetails("","","")),"1","6 sc"),
            Page(State([CrochetInstructions("1","6 sc")], 1,
             SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

#Update Second Row
assert_equal(save_update(State([CrochetInstructions("1","1 sc"),
                                CrochetInstructions("2","2 sc")],
                               2,SpecialInstructions(SafetyEyes("","",False),False),
                               PatternDetails("","","")),"2","1 inc"),
    Page(State([CrochetInstructions("1","1 sc"),
                CrochetInstructions("2","1 inc")],
                2,
                SpecialInstructions(SafetyEyes("","",False),False),
                PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

@route
def update_instructions(state:State)->Page:
    """
    Displays update_instructions page
    Args:
        state(State): current state of application
    Returns: 
        Page: rendered update_instrutions page
    """
    return Page(state, [
        Header("Update Row Instructions"),
        "Which Row Number Would You Like To Update?\n",
        TextBox("row"),
        "\nType Updated Instructions:\n",
        TextBox("instructions"),
        Button("Save","save_update"),
        Button("Back","index")])

#initial update_instructions
assert_equal(update_instructions(State([],
                                       0,
                                       SpecialInstructions(SafetyEyes("","",False),False),
                                       PatternDetails("","",""))),
    Page(State([],
               0,
               SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
    [Header("Update Row Instructions"),
        "Which Row Number Would You Like To Update?\n",
        TextBox("row"),
        "Type Updated Instructions:",
        TextBox("instructions"),
        Button("Save","save_update"),
        Button("Back","index")]))

@route
def delete_row(state:State,row:int)->Page:
    """
    Displays the main page of the code Crochet Pattern Generator
    after saving delete_row
    Args:
        state (State): current state of application
        row(str): row number the user wants to delete
    Returns:   
        rendered main page
    """
    remove_row = None
    for instructions in state.total_instructions:
        if int(instructions.row) == row:
            remove_row = instructions
    if remove_row is not None:
        state.total_instructions.remove(remove_row)
    state.current_row = state.current_row - 1
    return index(state)

#delete one row
assert_equal(delete_row(State([CrochetInstructions("1","1 sc"),
                               CrochetInstructions("2","2 sc")],
                              2,
                              SpecialInstructions(SafetyEyes("","",False),False),
                              PatternDetails("","","")),2),
    Page(State([CrochetInstructions("1","1 sc")],
               1,
               SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

#No more instructions
assert_equal(delete_row(State([CrochetInstructions("1","1 sc")],
                              1,
                              SpecialInstructions(SafetyEyes("","",False),False),
                              PatternDetails("","","")),1),
    Page(State([],
               0,
               SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
                 [Header("Crochet Pattern Builder"),
                   "What Would You Like To Do?",
                   Button("Add a Row", "stitch_instructions"),
                   Button("Update a Row", "update_instructions"),
                   Button("Delete a Row", "delete_instructions"),
                   Button("Insert Pattern Info", "pattern_info"),
                   Button("Insert Additional Instructions", "additional_instructions"),
                   Button("View Generated Instructions", "final_crochet_instructions")]))

@route
def delete_instructions(state:State)->Page:
    """
    Displays the delete_instructions page
    Args:
        state (State): current state of application
    Returns:   
        rendered delete_instructions page
    """
    return Page(state, [
        Header("Delete Row Instructions"),
        "Which Row Number Would You Like to Delete?\n",
        TextBox("row"),
        Button("Save","delete_row"),
        Button("Back","index")])

#initial delete instructions
assert_equal(delete_instructions(State([],
                                       0,
                                       SpecialInstructions(SafetyEyes("","",False),False),
                                       PatternDetails("","",""))),
    Page(State([],
               0,
               SpecialInstructions(SafetyEyes("","",False),False),
               PatternDetails("","","")),
    [Header("Delete Row Instructions"),
        "Which Row Number Would You Like to Delete?\n",
        TextBox("row"),
        Button("Save","delete_row"),
        Button("Back","index")]))

start_server(State([],
                   1,
                   SpecialInstructions(SafetyEyes("","",False),False),
                   PatternDetails("","","")))
