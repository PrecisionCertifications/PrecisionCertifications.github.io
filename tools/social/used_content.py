"""Content plan for Oct 30 - Nov 28 extra daily posts."""
SITE = "precisioncertifications.com"

QUIZ_DATES = ["2026-10-30", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09",
              "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18",
              "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25", "2026-11-27",
              "2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04",
              "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11",
              "2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18",
              "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24",
              "2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01"]

# (question, [A, B, C], correct letter, explanation)
QUIZZES = [
    ("How long is an IPC CIS certification valid?", ["1 year", "2 years", "5 years"], "B",
     "CIS certifications are valid for 2 years."),
    ("In IPC certification, what does CIS stand for?", ["Certified IPC Specialist", "Certified Inspection Supervisor", "Circuit Inspection Standard"], "A",
     "CIS stands for Certified IPC Specialist, the certification technicians, inspectors and operators earn."),
    ("What does ESD stand for?", ["Electronic safety device", "Electrostatic discharge", "Electrical solder defect"], "B",
     "ESD is electrostatic discharge, and it can damage sensitive parts without anyone noticing."),
    ("Which standard covers cable and wire harness assemblies?", ["IPC-A-610", "J-STD-001", "IPC/WHMA-A-620"], "C",
     "IPC/WHMA-A-620 is the standard for cable and wire harness assemblies."),
    ("Which IPC product class has the most demanding requirements?", ["Class 1", "Class 2", "Class 3"], "C",
     "Class 3 covers high-performance hardware where downtime can't be tolerated, so its criteria are the tightest."),
    ("In IPC-A-610, which condition is not a defect but signals a process to watch?", ["Target", "Process Indicator", "Defect"], "B",
     "A Process Indicator isn't a defect, but it tells you something in the process needs attention."),
    ("Which of these does NOT belong on an ESD-safe workstation?", ["Grounded mat", "Wrist strap", "Foam coffee cup"], "C",
     "Common foam cups and plastics can hold a static charge. Keep them off the bench."),
    ("Which standard covers rework, modification and repair of electronic assemblies?", ["IPC-7711/7721", "IPC-A-600", "IPC-6012"], "A",
     "IPC-7711/7721 covers rework, modification and repair of electronic assemblies."),
    ("What's the right way to pick up a circuit board?", ["By the edges", "By pressing on the components", "By the connector pins"], "A",
     "Handle boards by the edges to keep oils and salts off solderable surfaces and to avoid damaging parts."),
    ("What is the main job of flux?", ["Cool the joint faster", "Remove oxides so solder can wet the surfaces", "Change the color of the solder"], "B",
     "Flux removes oxides so the solder can wet and bond to the surfaces."),
    ("IPC-A-600 is used to judge the acceptability of:", ["Bare printed boards", "Wire harnesses", "Soldering stations"], "A",
     "IPC-A-600 covers bare printed boards, inside and out."),
    ("When a customer drawing conflicts with the IPC standard, what generally takes precedence?", ["The IPC standard", "The customer's procurement documents and drawing", "The operator's judgment"], "B",
     "The procurement documents and drawing agreed with the customer come before the standard."),
    ("In soldering, what does 'wetting' mean?", ["Cleaning the board with water", "Solder flowing and bonding to the metal surface", "Applying conformal coating"], "B",
     "Wetting is solder flowing out and bonding to the metal surface. Good wetting is a key sign of a good joint."),
    ("J-STD-001 sets requirements for:", ["Soldered electrical and electronic assemblies", "Bare board fabrication", "Cable harness testing only"], "A",
     "J-STD-001 is the requirements standard for soldered electrical and electronic assemblies."),
    ("What commonly causes nicked or broken wire strands?", ["Good lighting", "Worn or wrong-size strippers", "A clean iron tip"], "B",
     "Worn blades or the wrong stripper setting for the wire gauge are common causes of nicked strands."),
    ("The Space Addendum adds requirements for hardware built for:", ["Consumer electronics", "Space and military applications", "Household appliances"], "B",
     "The Space Addenda add requirements on top of J-STD-001 and IPC/WHMA-A-620 for space and military hardware."),
    ("IPC-6012 is the specification for:", ["Rigid printed boards", "Cable harnesses", "Rework and repair"], "A",
     "IPC-6012 is the qualification and performance specification for rigid printed boards."),
    ("How often should you test your ESD wrist strap?", ["Once a year", "Before each shift or use", "Only when it breaks"], "B",
     "Test it at the start of every shift, or as often as your ESD program requires."),
    ("IPC-A-610 is best described as:", ["A design guide", "An acceptability standard for electronic assemblies", "A soldering iron manual"], "B",
     "IPC-A-610 is the Acceptability of Electronic Assemblies, the most widely used inspection standard."),
    ("How early can you schedule CIS recertification to avoid a gap?", ["Up to 6 months before expiration", "Only after it expires", "2 weeks before expiration"], "A",
     "Schedule recertification within 6 months before your expiration date to stay current without a gap."),
    ("In IPC-7711/7721, which part covers repair and modification?", ["IPC-7711", "IPC-7721", "Neither, it's in IPC-A-610"], "B",
     "IPC-7711 covers rework; IPC-7721 covers repair and modification."),  # 21, 2026-11-30
    ("What is the main purpose of conformal coating?", ["Protect assemblies from moisture, dust and contaminants", "Make solder joints stronger", "Conduct heat away from the pads"], "A",
     "Conformal coating protects assemblies from moisture, dust and contaminants."),  # 22
    ("A disturbed solder joint is usually caused by:", ["Too much flux", "Using a wrist strap", "Movement while the solder cools"], "C",
     "Movement while the solder cools leaves a disturbed joint."),  # 23
    ("On a circuit board, what does PTH stand for?", ["Printed trace height", "Plated through-hole", "Primary test hole"], "B",
     "PTH stands for plated through-hole."),  # 24
    ("In wire and harness work, what does AWG describe?", ["Insulation color", "Connector type", "Wire size"], "C",
     "AWG (American Wire Gauge) describes wire size."),  # 25, 2026-12-04
    ("What is a solder bridge?", ["Solder joining conductors that should not be connected", "A jumper wire added during rework", "A type of solder alloy"], "A",
     "A solder bridge is solder joining conductors that should not be connected."),  # 26, 2026-12-07
    ("In electronics assembly, what does SMT stand for?", ["Standard mounting test", "Surface mount technology", "Solder mask thickness"], "B",
     "SMT stands for surface mount technology."),  # 27
    ("What is the main job of solder mask on a printed board?", ["Add strength to components", "Mark component values", "Insulate and protect circuitry and help prevent bridging"], "C",
     "Solder mask insulates and protects circuitry and helps prevent solder bridges."),  # 28
    ("In harness work, what is a crimp?", ["A kink in the wire", "A connection made by pressing a contact onto the conductor", "A heat-shrink marker label"], "B",
     "A crimp is a connection made by pressing a contact onto the conductor."),  # 29
    ("In manufacturing, what does FOD stand for?", ["Foreign object debris", "Final operation document", "Flux on device"], "A",
     "FOD stands for foreign object debris."),  # 30, 2026-12-11
    ("What commonly causes a grainy, poorly wetted solder joint?", ["Not enough heat during soldering", "Using an ESD mat", "Handling the board by its edges"], "A",
     "Not enough heat can leave a joint poorly wetted and grainy."),  # 31, 2026-12-14
    ("In electronics, what does BGA stand for?", ["Board ground assembly", "Bonded gold anchor", "Ball grid array"], "C",
     "BGA stands for ball grid array."),  # 32
    ("In an ESD control program, what is an EPA?", ["Electrical power adapter", "ESD protected area", "Emergency parts allocation"], "B",
     "An EPA is an ESD protected area, where static is controlled so sensitive parts aren't damaged."),  # 33
    ("Heat shrink tubing on a harness is mainly used to:", ["Measure wire length", "Remove flux residue", "Insulate and protect splices and terminations"], "C",
     "Heat shrink tubing insulates and protects splices and terminations."),  # 34
    ("In a solder joint, what is a void?", ["An empty space or cavity inside the solder", "A missing component", "A label on the board"], "A",
     "A void is an empty space or cavity inside the solder."),  # 35, 2026-12-18
    ("In harness work, what is a splice?", ["A connector housing", "A connection joining two or more conductors", "A wire marker label"], "B",
     "A splice is a connection joining two or more conductors."),  # 36, 2026-12-21
    ("What is a 'tombstoned' component?", ["A part marked obsolete", "A part glued upside down", "A chip component standing up on one end"], "C",
     "A tombstoned component is a chip part that has lifted and stands up on one end."),  # 37
    ("What is dewetting?", ["Solder that coated a surface, then pulled back into irregular mounds", "Solder that never touched the surface", "Moisture trapped under conformal coating"], "A",
     "Dewetting is when solder coats a surface, then pulls back into irregular mounds."),  # 38
    ("What is a fiducial mark on a board used for?", ["Showing the board revision", "An optical alignment reference for assembly equipment", "A grounding point for ESD"], "B",
     "A fiducial is an optical alignment reference for assembly equipment."),  # 39, 2026-12-24 (answer revealed 2026-12-28)
    ("What does PCB stand for?", ["Printed circuit board", "Power control box", "Primary component base"], "A",
     "PCB stands for printed circuit board."),  # 40, 2026-12-28
    ("Why does an ESD wrist strap cord have a built-in resistor?", ["To speed up the discharge", "To limit current for the wearer's safety", "To measure humidity at the bench"], "B",
     "The resistor limits current so the wearer is protected."),  # 41
    ("On an open-barrel crimp, what is the bellmouth?", ["A small flare at the end of the crimp barrel", "A type of connector housing", "A bent contact pin"], "A",
     "The bellmouth is a small flare at the end of the crimp barrel that helps protect the strands."),  # 42
    ("What is a lifted pad?", ["A pad separated from the board's base material", "A raised component label", "A pad with extra solder"], "A",
     "A lifted pad has separated from the board's base material."),  # 43
    ("In IPC-A-610, a Target condition is:", ["The minimum acceptable condition", "A close-to-perfect, preferred condition", "A defect that needs rework"], "B",
     "Target is a close-to-perfect, preferred condition. It's desirable but not always required."),  # 44, 2027-01-01 (answer revealed 2027-01-04)
]

TIP_DATES = QUIZ_DATES  # 6:30 PM weekdays
TIPS = [
    ("Test your wrist strap every shift", "A strap with a broken cord or loose band can look fine and do nothing. Test it at the start of every shift."),
    ("Keep food and drinks off the bench", "Oils, crumbs and spills contaminate boards and solderable surfaces. Eat and drink away from the work area."),
    ("Handle boards by the edges", "Fingerprints leave oils and salts behind. Use gloves or finger cots when your process calls for them."),
    ("Keep your iron tip tinned", "Clean the tip, then re-tin it before you set the iron down. A tinned tip transfers heat better and lasts longer."),
    ("Heat the joint, not the solder", "Heat the lead and the pad together, then feed solder into the joint. Carrying solder on the tip burns off the flux."),
    ("Match the tip to the job", "Too small and it struggles to heat the joint. Too big and it can damage nearby parts. Pick a tip that fits the pad."),
    ("Check your wire strippers", "Worn blades or the wrong setting for the gauge are common causes of nicked or broken strands."),
    ("Use matched crimp tools and contacts", "Use the tool and settings the contact maker specifies. The wrong tool can make a crimp that looks right and isn't."),
    ("Snug, not crushed", "Cable ties and lacing should hold the bundle without cutting or deforming the insulation."),
    ("Respect the bend radius", "Sharp bends stress conductors and insulation. Follow the minimum bend radius in your drawing or standard."),
    ("Inspect at the right magnification", "Too little and you miss defects. Too much and acceptable conditions start to look like defects."),
    ("Light the inspection station well", "Good, even lighting makes defects easier to see and keeps calls consistent between inspectors."),
    ("Know the four conditions", "IPC-A-610 sorts criteria into Target, Acceptable, Process Indicator and Defect. Know which one you're looking at."),
    ("Know the order of precedence", "When requirements conflict: the customer's procurement documents first, then the drawing, then the standard."),
    ("Know which revision you build to", "Contracts call out a specific revision of a standard. Make sure your team works to the one your customer specified."),
    ("Follow your cleaning requirements", "Some flux residues can stay and some can't. Follow your process and your customer's requirements."),
    ("Move sensitive parts in ESD-safe packaging", "Use shielding bags or ESD-safe containers whenever parts leave a protected area."),
    ("Segregate nonconforming product", "Tag and separate rejected work right away so it can't slip back into the line."),
    ("Track every expiration date in one place", "List each person, their standard and expiration date, and set a reminder 6 months out."),
    ("Calibrate and verify your tools", "Crimp tools, torque tools and soldering stations drift over time. Keep them on a verification schedule."),
    ("Keep your bench organized", "Separate tools, parts and paperwork. An organized bench cuts down on mix-ups and FOD."),  # 21, 2026-11-30
    ("Check shelf life on materials", "Solder paste, flux and coatings have shelf lives and storage conditions. Check the label and follow your process."),
    ("Let the joint cool undisturbed", "Moving a part while the solder cools can leave a disturbed joint. Hold steady until it sets."),
    ("Document your rework", "Record what was reworked, how and by whom. Traceability matters when questions come up later."),
    ("Protect wires from sharp edges", "Route harnesses away from sharp edges and hot surfaces. Use grommets or sleeving where your drawing calls for them."),  # 25, 2026-12-04
    ("Use the right amount of flux", "Enough to do the job, not a puddle. Follow your process for flux type and cleaning."),  # 26, 2026-12-07
    ("Handle moisture-sensitive parts with care", "Some parts absorb moisture and can be damaged during reflow. Follow your dry storage and handling rules."),
    ("Inspect before you cover it up", "Check joints and terminations before sleeving, heat shrink or coating goes on. Covered defects are hard to find."),
    ("A crimp can look right and still fail", "Use the pull tests and checks your process specifies, and verify after any tool or contact change."),
    ("Watch for solder wicking", "When tinning stranded wire, keep solder from wicking up under the insulation, where the wire needs to flex."),  # 30, 2026-12-11
    ("Preheat when the job calls for it", "Heavy parts and large ground planes pull heat away. Use the preheat your process allows instead of cranking up the iron."),  # 31, 2026-12-14
    ("Keep strands in their natural lay", "After stripping, don't untwist or birdcage the strands before you tin or crimp."),
    ("Not sure? Flag it and ask", "If you can't make the call, set it aside and get a second look. A question beats a guess."),
    ("Keep the drawing at the bench", "Work from the current drawing and work instructions, not from memory."),
    ("Clean before you inspect", "Flux residue and debris can hide defects. Clean per your process before final inspection."),  # 35, 2026-12-18
    ("Damp sponge, not a soaked one", "A soaking-wet sponge cools and shocks the tip. Wring it out, or use brass wool if your process allows."),  # 36, 2026-12-21
    ("Strip to the right length", "Too short and the contact won't seat on the conductor. Too long and bare wire is exposed. Follow the specified strip length."),  # 37
    ("Form leads, don't kink them", "Use proper lead-forming tools and keep bends away from the component body as your standard requires."),  # 38
    ("Clean up before the break", "Before a shutdown, store parts in ESD-safe packaging, cover materials and power down irons. Restart is easier at a clean bench."),  # 39, 2026-12-24
    ("Replace worn iron tips", "A pitted or dewetted tip won't transfer heat well. Replace it instead of turning up the temperature."),  # 40, 2026-12-28
    ("Check your mat's ground", "An ESD mat only works when it's connected to ground. Check the cord and connections as your ESD program requires."),  # 41
    ("Label work in progress", "Mark partial builds so the next shift knows exactly where you stopped and what's left."),  # 42
    ("Clean your optics", "Dirty lenses and weak lights hide defects. Clean magnifiers and replace failing lights before the next shift."),  # 43
    ("Keep hand tools in shape", "Bent tweezers and dull cutters damage leads and parts. Replace worn hand tools instead of working around them."),  # 44, 2027-01-01
]

MYTHS = {
    "solder": ("More solder makes a stronger joint.", "Excess solder can hide the joint and may not be acceptable. The goal is good wetting with the right amount."),
    "forever": ("Once you're certified, you're certified for life.", "CIS certifications are valid for 2 years. Recertify before they expire."),
    "shiny": ("A shiny joint is always a good joint.", "Lead-free joints often look duller and can still be acceptable. Judge against the criteria, not the shine."),
    "esd": ("If you don't feel a shock, there's no ESD damage.", "Sensitive parts can be damaged by discharges far too small for you to feel."),
    "class3": ("Class 3 is just Class 2 with more paperwork.", "Class 3 has tighter acceptance criteria for hardware where performance is critical."),
    "refresher": ("Experienced techs don't need refresher training.", "Standards get revised. Recertification keeps everyone working to current requirements."),
    "gloves": ("Wearing gloves means I don't need a wrist strap.", "Gloves don't ground you. Use the ESD controls your program requires, like a tested wrist strap."),  # 2026-11-29
    "hotter": ("A hotter iron gets the job done faster and better.", "Use the temperature and dwell time your process calls for. Too much heat can damage pads and parts."),  # 2026-12-05
    "recert": ("Recertification is the same as starting from scratch.", "CIS recertification is typically a shorter class than initial certification, built for people already certified."),  # 2026-12-06
    "testpass": ("If it passes electrical test, it meets workmanship requirements.", "Electrical test and visual inspection check different things. An assembly can work today and still have defects."),  # 2026-12-12
    "inspectorsonly": ("IPC certification is only for inspectors.", "Operators, assemblers, technicians and inspectors can all earn CIS certification to the standards they work to."),  # 2026-12-13
    "wirecolor": ("Wire color tells you the wire size.", "Color is for identification. Check the wire marking, the drawing or the gauge, not the color."),  # 2026-12-19
    "bigcompanies": ("Only big companies need IPC certification.", "Shops of any size can certify their people when customers or contracts call for it."),  # 2026-12-20
    "noclean": ("No-clean flux means you never have to clean.", "No-clean residue can often stay, but your customer or process may still require cleaning, such as before conformal coating."),  # 2026-12-25
    "610vs001": ("IPC-A-610 and J-STD-001 are the same thing.", "J-STD-001 sets requirements for building soldered assemblies. IPC-A-610 is the acceptability standard used to inspect them. They work together."),  # 2026-12-27
    "strapsleeve": ("A wrist strap works fine worn over your sleeve.", "The strap needs snug contact with your skin to drain static. Wear it against bare skin and test it every shift."),  # 2027-01-02
    "rework": ("Rework is just soldering, so anyone can do it.", "Rework and repair use specific methods, like those in IPC-7711/7721, to avoid damaging boards and parts."),  # 2027-01-03
}

ASKS = {
    "halloween": ("Happy Halloween", "What's the scariest thing you've ever found on a bench?", "Tell us in the comments"),
    "toughest": ("Your turn", "What's the toughest defect to make a call on?", "Tell us in the comments"),
    "leadfree": ("This or that", "Tin-lead or lead-free: which do you prefer to work with?", "Comment your pick"),
    "years": ("Your turn", "How many years have you been in the trade?", "Drop your number below"),
    "tag": ("Shout-out", "Tag a tech with the steadiest hands you know", "Tag them in the comments"),
    "tool": ("Your turn", "What's one tool you can't work without?", "Tell us in the comments"),
    "cert": ("Your turn", "Which IPC certification do you hold?", "610, 001, 620, 7711/7721, 600 or 6012?"),
    "inspector": ("Finish the sentence", "The best inspector I ever worked with always...", "Finish it in the comments"),
    "misunderstood": ("Your turn", "What's the most misunderstood requirement in your standard?", "Tell us in the comments"),
    "thankful": ("Happy Thanksgiving", "What's one thing about your trade you're thankful for?", "Tell us in the comments"),  # 2026-11-26
    "advice": ("Your turn", "What's the best advice you got as a new tech?", "Tell us in the comments"),  # 2026-11-29
    "firstbuild": ("Your turn", "What was the first board or harness you ever built?", "Tell us in the comments"),  # 2026-12-06
    "focus": ("Your turn", "What's your best trick for staying sharp on a long inspection shift?", "Tell us in the comments"),  # 2026-12-12
    "solderrework": ("This or that", "Building new or doing rework: which do you enjoy more?", "Comment your pick"),  # 2026-12-19
    "skill2027": ("Your turn", "What's one skill you want to sharpen in 2027?", "Tell us in the comments"),  # 2026-12-20
    "christmas": ("Merry Christmas", "Working through the holidays or enjoying the shutdown?", "Tell us in the comments"),  # 2026-12-25
    "win2026": ("Your turn", "What was your team's biggest win of 2026?", "Tell us in the comments"),  # 2026-12-26
    "hotair": ("This or that", "SMT rework: hot air or soldering iron first?", "Comment your pick"),  # 2026-12-27
    "shift": ("This or that", "Day shift or night shift: which do you prefer?", "Comment your pick"),  # 2027-01-02
}

PROMOS = {
    "audit": "Free certification expiration audit card (promo-audit.jpg)",  # 2026-12-05
    "intro-onsite": "Bring certification to your facility: introductory pricing on first on-site class (promo-intro-onsite.jpg)",  # 2026-12-13
    "audit-2027": "Plan for 2027: free expiration audit + introductory pricing (promo-audit-2027.jpg)",  # 2026-12-26
}
SPOTLIGHTS_USED = {"7711": "course-7711.jpg, 2027-01-03"}

SPOTLIGHTS = {
    "jstd001": ("IPC J-STD-001", "ipc-j-std-001", "Requirements for soldered electrical and electronic assemblies",
                [("Who it's for", "Experienced hand solderers, assemblers, inspectors and process engineers"),
                 ("Class length", "4 to 4.5 days for all modules"),
                 ("Recertification", "About 2 to 2.5 days")]),
    "a610": ("IPC-A-610", "ipc-a-610", "Acceptability of electronic assemblies",
             [("Who it's for", "Inspectors, quality techs, operators, buyers and supervisors"),
              ("Class length", "Up to 3 to 3.5 days for all modules"),
              ("Prerequisite", "None")]),
    "a620": ("IPC/WHMA-A-620", "ipc-whma-a-620", "Requirements and acceptance for cable and harness assemblies",
             [("Who it's for", "Harness builders, cable techs, inspectors and quality staff"),
              ("Class length", "About 3 days for all modules"),
              ("Hands-on add-on", "1 to 1.5 day bench session")]),
    "7711": ("IPC-7711/7721", "ipc-7711-7721", "Rework, modification and repair of electronic assemblies",
             [("Who it's for", "Rework and repair techs who already solder well"),
              ("Hands-on", "Roughly 85% bench work"),
              ("Class length", "4 to 4.5 days")]),
    "space": ("Space Addendum", "space-addendum", "Added requirements for space and military hardware",
              [("For", "J-STD-001 and IPC/WHMA-A-620"),
               ("Who it's for", "Teams building flight or military hardware"),
               ("Format", "Add-on to the base certification")]),
    "a600": ("IPC-A-600", "ipc-a-600", "Acceptability of printed boards",
             [("Who it's for", "Incoming inspection and supplier quality teams"),
              ("Class length", "About 2.5 days for all modules"),
              ("Prerequisite", "None")]),
    "6012": ("IPC-6012", "ipc-6012", "Qualification and performance of rigid printed boards",
             [("Who it's for", "Quality and supplier quality engineers and buyers"),
              ("Class length", "About 3.5 days"),
              ("Prerequisite", "None")]),
}
