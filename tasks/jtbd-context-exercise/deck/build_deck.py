"""Build the hothouse deck on the house template. Run with the venv python:
   python build_deck.py   -> jobs-and-context-deck.pptx
"""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

NAVY = RGBColor(0x00, 0x3A, 0x6F)
GREEN = RGBColor(0x15, 0x81, 0x58)
GREY = RGBColor(0xF3, 0xF3, 0xF3)
MID = RGBColor(0x59, 0x59, 0x59)
INK = RGBColor(0x1F, 0x1F, 0x1F)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PALE = RGBColor(0xE6, 0xEE, 0xF5)   # tint of the house navy
PALEG = RGBColor(0xE4, 0xF2, 0xEC)  # tint of the house green

prs = Presentation("template.pptx")
L = {l.name: l for l in prs.slide_layouts}
TITLE, CONTENT = L["TITLE"], L["1_Custom Layout_1_13"]

# remove the template's sample slides
ids = prs.slides._sldIdLst
for sld in list(ids):
    prs.part.drop_rel(sld.rId)
    ids.remove(sld)



def flat(sh):
    """No drop shadows, ever: drop the shape's theme style reference and set an empty effect list."""
    sp = sh._element
    for st in sp.findall("{http://schemas.openxmlformats.org/presentationml/2006/main}style"):
        sp.remove(st)
    sh.shadow.inherit = False


def slide(title):
    s = prs.slides.add_slide(CONTENT)
    s.shapes.title.text = title
    return s


def box(s, x, y, w, h, text, fill=NAVY, color=WHITE, size=11, bold=True,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, italic=False, name=None):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        sh.name = name
    flat(sh)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    paras = text if isinstance(text, list) else [text]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        runs = p if isinstance(p, list) else [(p, bold)]
        for t, b in runs:
            r = para.add_run()
            r.text = t
            r.font.size = Pt(size)
            r.font.bold = b
            r.font.italic = italic
            r.font.color.rgb = color
    return sh


def text(s, x, y, w, h, paras, size=11, color=INK, bullets=False, anchor=MSO_ANCHOR.TOP,
         align=PP_ALIGN.LEFT, space=4):
    """paras: list of str or list of (text, bold) runs."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(space)
        runs = p if isinstance(p, list) else [(p, False)]
        if bullets:
            pPr = para._p.get_or_add_pPr()
            pPr.set("marL", "171450")
            pPr.set("indent", "-171450")
            bu = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buChar", {"char": "●"})
            sz = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buSzPct", {"val": "70000"})
            pPr.append(sz)
            pPr.append(bu)
        for t, b in runs:
            r = para.add_run()
            r.text = t
            r.font.size = Pt(size)
            r.font.bold = b
            r.font.color.rgb = color
    return tb


def table(s, x, y, w, col_w, rows, size=9, header_fill=NAVY, row_h=0.3, first_bold=True):
    """rows[0] is the header. col_w are fractions."""
    n, m = len(rows), len(rows[0])
    gt = s.shapes.add_table(n, m, Inches(x), Inches(y), Inches(w), Inches(row_h * n))
    t = gt.table
    tblPr = t._tbl.tblPr
    for a in ("bandRow", "firstRow"):
        tblPr.set(a, "0")
    st = tblPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId")
    if st is not None:
        tblPr.remove(st)
    for j, f in enumerate(col_w):
        t.columns[j].width = Inches(w * f)
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(row_h)
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.margin_left = c.margin_right = Inches(0.06)
            c.margin_top = c.margin_bottom = Inches(0.03)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.fill.solid()
            c.fill.fore_color.rgb = header_fill if i == 0 else (GREY if i % 2 == 0 else WHITE)
            tf = c.text_frame
            tf.word_wrap = True
            r = tf.paragraphs[0].add_run()
            r.text = val
            r.font.size = Pt(size)
            r.font.bold = (i == 0) or (j == 0 and first_bold)
            r.font.color.rgb = WHITE if i == 0 else INK
    return gt


def note(s, t):
    s.notes_slide.notes_text_frame.text = t


LEAD_COL = {"Person leads": GREEN, "Person decides": GREEN,
            "Agent drafts, person settles": NAVY, "Agent drafts, person decides": NAVY,
            "Agent to agent": MID}
LEAD_SHORT = {"Person leads": "Person leads", "Person decides": "Person decides",
              "Agent drafts, person settles": "Agent drafts", "Agent drafts, person decides": "Agent drafts",
              "Agent to agent": "Agent to agent"}


def task_slide(title, intro, jobs, ends, example, n):
    """jobs: list of (num, name, lead)."""
    s = slide(title)
    text(s, 0.5, 0.72, 9.0, 0.45, [intro], size=11, color=MID)
    top, avail = 1.25, 3.55
    rh = min(0.62, avail / len(jobs))
    fs = 11 if len(jobs) <= 6 else 10
    for i, (num, name, lead) in enumerate(jobs):
        y = top + i * rh
        box(s, 0.5, y, 0.55, rh - 0.06, num, fill=NAVY, size=fs)
        box(s, 1.08, y, 3.55, rh - 0.06, name, fill=GREY, color=INK, size=fs, bold=False, align=PP_ALIGN.LEFT)
        box(s, 4.66, y, 1.2, rh - 0.06, LEAD_SHORT[lead], fill=LEAD_COL[lead], size=8)
    box(s, 6.15, 1.25, 3.35, 0.3, "Ends with", fill=GREEN, size=10)
    text(s, 6.15, 1.58, 3.35, 1.1, [ends], size=10)
    box(s, 6.15, 2.85, 3.35, 0.3, "In the example", fill=NAVY, size=10)
    text(s, 6.15, 3.18, 3.35, 1.65, [example], size=10)
    return s


# ---------------------------------------------------------------- 1 title
s = prs.slides.add_slide(TITLE)
s.shapes.title.text = "From goal to agreed path to market: the jobs to be done, and the context they need"
s.placeholders[1].text = "Working draft for discussion · December 2026"

# ---------------------------------------------------------------- 2 purpose
s = slide("We want your judgment on two things: the jobs, and the context they need")
cols = [("The jobs", "The work that takes a product manager's goal to a path to market every owner has agreed to: eight tasks, 49 jobs, each marked by who leads."),
        ("The context", "What people and agents need to know to do those jobs well: enterprise-wide, for each platform, and for each operational process."),
        ("Your input", "Are these the jobs? Is this the context? How prescriptive, how standard, and who owns it?")]
for i, (h, b) in enumerate(cols):
    x = 0.5 + i * 3.1
    box(s, x, 1.3, 2.8, 0.7, h, fill=NAVY if i < 2 else GREEN, size=14)
    text(s, x, 2.15, 2.8, 1.8, [b], size=11)
text(s, 0.5, 4.3, 9.0, 0.5, [[("One fictional example runs through the whole deck: ", True), ("a retail bank puts a personal-loan offer on the home screen of its app.", False)]], size=11)
note(s, "Nothing here is settled. Both halves are drafts for the room to change.")

# ---------------------------------------------------------------- 3 who acts
s = slide("Four kinds of participant do the work, and two of them are usually agents")
actors = [("The person", "Carries the idea, holds the thesis and makes the calls. Usually a product manager, though not always."),
          ("Product advisor agent", "A general-purpose partner. Knows how good product work is done and roughly how the organisation fits together."),
          ("Capability and process owners", "One for each platform, shared capability and operational process. Usually reached through the owner's agent and knowledge base, which know the area in depth."),
          ("Human experts", "Needed where knowledge is unwritten, a rule is unclear, or there is a real trade-off.")]
for i, (h, b) in enumerate(actors):
    y = 1.0 + i * 0.98
    box(s, 0.5, y, 2.4, 0.8, h, fill=GREEN if i in (0, 3) else NAVY, size=12)
    text(s, 3.05, y, 6.45, 0.8, [b], size=11, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 4 eight tasks
s = slide("Eight tasks take a goal to a path to market that every owner has agreed to")
tasks = [("1", "Frame the goal", "An outcome, what is known, the appetite"),
         ("2", "Generate and choose concepts", "A few concepts to shape"),
         ("3", "Shape the intent", "Statement of intent, journey, change profile"),
         ("4", "Define the requirements", "Requirements an owner could answer"),
         ("5", "Find what each requirement touches", "Dependency map, gaps, questions"),
         ("6", "Engage the owners", "Every dependency answered, with options"),
         ("7", "Choose the path to market", "One path, trade-offs accepted"),
         ("8", "Reach agreements and commit", "An agreement on every dependency")]
for i, (n, name, ends) in enumerate(tasks):
    col, row = i % 4, i // 4
    x, y = 0.5 + col * 2.28, 1.0 + row * 1.85
    arrow = s.shapes.add_shape(MSO_SHAPE.PENTAGON, Inches(x), Inches(y), Inches(2.16), Inches(0.75))
    flat(arrow)
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = NAVY if i < 5 else GREEN
    arrow.line.fill.background()
    tf = arrow.text_frame
    tf.word_wrap = True
    tf.margin_left, tf.margin_right = Inches(0.08), Inches(0.25)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    r = tf.paragraphs[0].add_run()
    r.text = f"{n}. {name}"
    r.font.size, r.font.bold, r.font.color.rgb = Pt(10), True, WHITE
    text(s, x, y + 0.8, 2.1, 0.75, [[("Ends with: ", True), (ends, False)]], size=9)
text(s, 0.5, 4.65, 9.0, 0.4, ["Tasks 3 to 8 loop: what an owner says, or what a timeline shows, often sends a requirement or the intent back to be reshaped."], size=10, color=MID)
note(s, "The first five tasks get to a map and a set of questions. The last three (green) turn those into answers, a chosen path and agreements.")

# ---------------------------------------------------------------- 5 who leads
s = slide("Most jobs are drafted by an agent and settled by a person; four happen agent to agent")
leads = [("30", "Agent drafts, person settles", "An agent produces the first full version; the person edits and decides.", NAVY),
         ("10", "Person leads", "The person forms the view; agents challenge it and fill gaps.", GREEN),
         ("5", "Person decides", "A call only the person can make: appetite, scope, the path, the commitment.", GREEN),
         ("4", "Agent to agent", "The advisor works directly with owners' agents, within what each agent may answer or commit. The person sees the outcome.", MID)]
for i, (n, h, b, c) in enumerate(leads):
    y = 1.0 + i * 0.95
    box(s, 0.5, y, 1.0, 0.8, n, fill=c, size=28)
    text(s, 1.65, y, 7.85, 0.8, [[(h, True)], b], size=11, anchor=MSO_ANCHOR.MIDDLE, space=2)
text(s, 0.5, 4.8, 9.0, 0.3, ["Counts are across all 49 jobs."], size=9, color=MID)
note(s, "Agent to agent is the new arrangement, and the one to test with the room: it is where the time saving is and where trust matters most.")

# ---------------------------------------------------------------- 6-13 task slides
task_slide("Task 1 turns a broad goal into an outcome worth pursuing",
           "The starting point: a product manager has a high-level goal.",
           [("1.1", "Define the outcome", "Person leads"),
            ("1.2", "Start from what is known", "Agent drafts, person settles"),
            ("1.3", "Test the framing", "Person leads"),
            ("1.4", "Set the appetite", "Person decides")],
           "An outcome with a measure, a target customer and a time frame; what is already known; the size of the bet and the risk accepted.",
           "The goal: more existing customers take their personal loan from the bank, not from a competitor.", 1)

task_slide("Task 2 widens the field of answers, then narrows it",
           "Several distinct concepts, checked roughly against what exists, before any is shaped in depth.",
           [("2.1", "Widen the field", "Person leads"),
            ("2.2", "Rough-check each concept", "Agent drafts, person settles"),
            ("2.3", "Choose what to shape", "Person decides")],
           "A few concepts chosen for shaping.",
           "The concept chosen: a personal-loan offer on the app home screen, for customers likely to qualify, with a tap-through to a pre-filled application.", 2)

task_slide("Task 3 turns a concept into a commitment someone could disagree with",
           "What changes, for whom, to what end, and what would prove it wrong.",
           [("3.1", "Agree the concept", "Person leads"),
            ("3.2", "Learn from past changes", "Agent drafts, person settles"),
            ("3.3", "Spell out the bet", "Person leads"),
            ("3.4", "Decide who it is for and who it is not", "Person leads"),
            ("3.5", "Walk the experience", "Agent drafts, person settles"),
            ("3.6", "Hunt for gaps", "Agent drafts, person settles"),
            ("3.7", "Profile the change", "Agent drafts, person settles"),
            ("3.8", "Set scope and trade-offs", "Person decides"),
            ("3.9", "Write and test the statement of intent", "Person leads")],
           "A one-page statement of intent, a walked journey with every end state, and a profile of what kind of change this is.",
           "About 400,000 customers are in scope. \"Pre-approved\" would imply a credit decision and heavy review, so the person chooses \"you may be eligible\" and accepts a lower response rate.", 3)

task_slide("Task 4 makes each requirement specific enough for an owner to answer",
           "Two sets of requirements: what the person wants, and what the organisation requires of any change like it.",
           [("4.1", "Derive requirements from the journey", "Agent drafts, person settles"),
            ("4.2", "Pin each requirement down", "Person leads"),
            ("4.3", "Cover exceptions and failures", "Agent drafts, person settles"),
            ("4.4", "Add organisational requirements", "Agent drafts, person settles"),
            ("4.5", "Add operational and measurement needs", "Agent drafts, person settles"),
            ("4.6", "Make requirements testable", "Agent drafts, person settles"),
            ("4.7", "Surface conflicts and scope costs", "Agent drafts, person decides"),
            ("4.8", "Check completeness", "Agent drafts, person settles")],
           "Requirements an owner could answer yes, no or at a cost, without first asking what was meant. Each has a test, a source and someone who can confirm it.",
           "\"Eligible\" becomes five exact conditions. Choosing the audience with fixed rules, not a predictive model, avoids a formal model review.", 4)

task_slide("Task 5 maps what each requirement touches, from the written record alone",
           "A dependency is anything the change needs that the team does not control.",
           [("5.1", "Translate requirements into capabilities", "Agent drafts, person settles"),
            ("5.2", "Find candidate providers", "Agent drafts, person settles"),
            ("5.3", "Check published platform limits", "Agent drafts, person settles"),
            ("5.4", "Find affected operational processes", "Agent drafts, person settles"),
            ("5.5", "Find data sources and terms", "Agent drafts, person settles"),
            ("5.6", "Find triggered approvals and reviews", "Agent drafts, person settles"),
            ("5.7", "Find capacity, funding and calendar constraints", "Agent drafts, person settles"),
            ("5.8", "Assign owners and log gaps", "Agent drafts, person settles"),
            ("5.9", "Assemble the map and prepare questions", "Agent drafts, person settles")],
           "A dependency map with an owner on every item, a list of what could not be found, and the questions for each owner.",
           "23 dependencies: 11 settled from the record, 5 routine requests, 7 needing a conversation with four owners and one human expert.", 5)

task_slide("Task 6 gets every dependency answered, with options where the answer is no",
           "A useful answer says what is possible, on what conditions, by when, and what else could work.",
           [("6.1", "Put each requirement to the capability owner", "Agent to agent"),
            ("6.2", "Establish what readiness takes with each process owner", "Agent to agent"),
            ("6.3", "Ask for options when the answer is no", "Agent to agent"),
            ("6.4", "Take to people what agents cannot settle", "Person leads"),
            ("6.5", "Record the answers and update the map", "Agent drafts, person settles")],
           "Every dependency answered: what is possible, on what conditions, by when, and the alternatives.",
           "The contact centre needs final wording 15 working days before launch and expects about 6,000 extra calls. The lending team can absorb 500 extra applications a week.", 6)

task_slide("Task 7 chooses a path to market from options that have been researched and compared",
           "Each constraint has options, and the options interact.",
           [("7.1", "Lay out the options for each open requirement", "Agent drafts, person settles"),
            ("7.2", "Assemble complete paths", "Agent drafts, person settles"),
            ("7.3", "Reconcile the timelines", "Agent drafts, person settles"),
            ("7.4", "Test each path against the goal", "Agent drafts, person settles"),
            ("7.5", "Choose the path", "Person decides")],
           "One chosen path, the trade-offs accepted, and the options set aside with reasons.",
           "Three paths. Showing all 400,000 customers at once would produce about 4,000 applications in a fortnight. The person chooses waves of 100,000 from 1 March.", 7)

task_slide("Task 8 ends with an agreement on every dependency, not a list of questions",
           "A path remains a plan until the people it depends on agree to it.",
           [("8.1", "Turn the path into a specific ask of each owner", "Agent drafts, person settles"),
            ("8.2", "Get a commitment or a counter-offer", "Agent to agent"),
            ("8.3", "Trade where commitments collide", "Person leads"),
            ("8.4", "Check the agreements add up", "Agent drafts, person settles"),
            ("8.5", "Commit, stop or go another round", "Person decides"),
            ("8.6", "Leave the next initiative better off", "Agent drafts, person settles")],
           "What each owner will do, by when and on what conditions; one package others can build from; a decision to commit, stop or go another round.",
           "21 of 23 dependencies agreed. The lending lead accepts waves only if the first is 50,000, and the person agrees.", 8)

# ---------------------------------------------------------------- 14 options
s = slide("A requirement that cannot be met as written has five possible moves")
moves = [("Use what exists", "As it is today"), ("Get set up", "On a platform that already does it"),
         ("Build or change", "Have something made or altered"), ("Wait", "For something already planned"),
         ("Change or drop", "The requirement itself")]
for i, (h, b) in enumerate(moves):
    x = 0.5 + i * 1.82
    box(s, x, 1.0, 1.7, 0.7, h, fill=NAVY, size=11)
    text(s, x, 1.75, 1.7, 0.5, [b], size=9, align=PP_ALIGN.CENTER)
table(s, 0.5, 2.5, 9.0, [0.34, 0.2, 0.46],
      [["Example: staff can see whether a caller was shown the offer", "Time", "What it means"],
       ["Build the screen change", "Eight weeks", "Best fit; misses a 1 March launch"],
       ["Use a lookup in an existing tool", "Two weeks", "One extra step for staff"],
       ["Drop the requirement for now", "No delay", "Weaker service; staff ask the customer"]], size=10, row_h=0.38)
text(s, 0.5, 4.3, 9.0, 0.6, ["Each option is compared on fit, time, cost, whose capacity it needs, which reviews it triggers and whether it can be reversed. The person adds what no record holds: relationships, preferences, what the business will wait for."], size=10, color=MID)

# ---------------------------------------------------------------- 15 what the example shows
s = slide("In the example, what the owners said changed the plan three times")
chg = [("The date", "The contact centre needs final wording by 8 February, so wording goes for approval on 25 January: two weeks earlier than first estimated."),
       ("The scope", "The screen change for staff takes eight weeks and would miss 1 March. A lookup in an existing tool goes in now; the screen change follows."),
       ("The rollout", "The lending team can absorb 500 extra applications a week. The offer goes out in waves, and the first wave is cut to 50,000 at the lending lead's request.")]
for i, (h, b) in enumerate(chg):
    x = 0.5 + i * 3.1
    box(s, x, 1.1, 2.8, 0.6, h, fill=GREEN, size=13)
    text(s, x, 1.85, 2.8, 2.2, [b], size=11)
text(s, 0.5, 4.3, 9.0, 0.6, ["None of these was in the statement of intent or the first dependency map. Each came from an owner, and each ended as an agreement."], size=11, color=INK)

# ---------------------------------------------------------------- 16 context principle
s = slide("Every job asks questions, and context exists to answer them")
rules = [("1", "If no job asks for it, we do not create it", "This is what stops the effort becoming \"document everything\"."),
         ("2", "If a job asks something nothing can answer, that is a gap", "And the gap gets a named owner."),
         ("3", "The questions the jobs ask become the tests for the context", "An entry is good enough when it answers the questions put to it.")]
for i, (n, h, b) in enumerate(rules):
    y = 1.1 + i * 1.15
    box(s, 0.5, y, 0.8, 0.9, n, fill=NAVY, size=24)
    text(s, 1.45, y, 8.05, 0.9, [[(h, True)], b], size=12, anchor=MSO_ANCHOR.MIDDLE, space=3)

# ---------------------------------------------------------------- 17 four levels
s = slide("Context sits at four levels, each with a different keeper")
table(s, 0.5, 1.0, 9.0, [0.27, 0.47, 0.26],
      [["Level", "What it covers", "Who keeps it"],
       ["A. Enterprise-wide", "Direction, customers, history, the map of what exists, the rules, how decisions are made, how good product work is done", "Central functions and the product organisation"],
       ["B. Each platform or shared capability", "What it does, where it stops, what it asks of its users, how to get changes made, what experience has taught", "The capability owner, with their agent"],
       ["C. Each operational process", "What it does, which changes affect it, what readiness takes, the rules it carries, what experience has taught", "The process owner, with their agent"],
       ["D. Context about the context", "How each item is labelled, what a good entry contains, how entries are tested, who keeps them alive", "Whoever runs the context effort"]],
      size=10, row_h=0.62)
text(s, 0.5, 4.3, 9.0, 0.6, ["The advisor works mainly from level A, plus a shallow read of B and C. An owner's agent works from the full depth of its own entry, which is why it asks sharper questions than the advisor."], size=10, color=MID)

# ---------------------------------------------------------------- 18 A
s = slide("Enterprise-wide context has seven categories")
A = [("A1 Direction and appetite", "Goals, measures and their definitions, risk appetite, size of bet"),
     ("A2 Customers and evidence", "Segments, signals, research, known sensitivities"),
     ("A3 Initiative memory", "What was tried, results, late findings, reusable rulings, what every change of a kind needs"),
     ("A4 The enterprise map", "Catalogue, shared capability names, connections, which features touched what"),
     ("A5 Rules and reviews", "Obligations, when each applies, the review catalogue, regulated terms"),
     ("A6 Decision heuristics", "Profile questions, which changes affect which processes, risk tiers, decision rights"),
     ("A7 Craft standards", "Forms, probe sets, the definition of ready, examples of good work")]
for i, (h, b) in enumerate(A):
    col, row = i % 4, i // 4
    x, y = 0.5 + col * 2.28, 1.0 + row * 1.9
    box(s, x, y, 2.16, 0.6, h, fill=NAVY, size=10)
    text(s, x, y + 0.65, 2.16, 1.1, [b], size=9)
box(s, 0.5 + 3 * 2.28, 2.9, 2.16, 1.75,
    [[("Much of A6 lives only in experienced people's heads today.", False)]], fill=PALE, color=INK, size=10, bold=False)

# ---------------------------------------------------------------- 19 B
s = slide("Each platform or shared capability needs five categories of context")
B = [("B1 Identity, ownership and authority", "Purpose · what it is not for · capabilities in shared terms · standing · owner · what the owner's agent may commit · neighbours"),
     ("B2 What it can do, and where it stops", "Supported features · configurable or needs a change · hard limits · known edges · surprises · quality of service · data it holds"),
     ("B3 What it asks of those who use it", "Standards imposed · what it needs from you · what it takes care of · what stays with you · reviews it triggers · cost"),
     ("B4 Getting onto it, and getting it changed", "Getting started · asking for a change · how long things take · calendar · how priorities are set · what is planned · making the change yourself"),
     ("B5 Experience and judgment", "Past uses · questions already answered · reasons behind the design · incidents · good patterns · the owner's questions · the owner's rules of thumb")]
for i, (h, b) in enumerate(B):
    y = 0.95 + i * 0.78
    box(s, 0.5, y, 3.0, 0.68, h, fill=NAVY, size=10)
    text(s, 3.6, y, 5.9, 0.68, [b], size=9, anchor=MSO_ANCHOR.MIDDLE)
note(s, "A platform is asked: can you do this? B2 is likely the thinnest today and the one validation conversations depend on most.")

# ---------------------------------------------------------------- 20 B2 example
s = slide("\"What it can do, and where it stops\" must be written at the level of a requirement")
table(s, 0.5, 0.95, 9.0, [0.24, 0.32, 0.44],
      [["Facet", "What it holds", "Example: home-screen content platform"],
       ["Supported features", "What it does today, feature by feature", "Three content positions; image, heading, 80 characters of text, one button"],
       ["Configurable or needs a change", "What a team can set up itself", "A new offer in an existing layout is self-service; a new layout needs the platform team"],
       ["Hard limits", "Volumes, speed, data freshness, coverage", "Audiences refreshed overnight; two offers per customer at most; phone app only"],
       ["Known edges", "Cases handled badly or not at all", "Joint accounts: content is chosen for the person signed in"],
       ["Surprises", "Behaviour that catches people out", "A dismissed item returns after an app update unless a setting is on"],
       ["Quality of service", "Reliability, and what happens on failure", "If unavailable, the home screen shows no offers"],
       ["Data it holds and shares", "What it records and what others can get", "Views and taps per customer, available next day"]],
      size=9, row_h=0.42)
text(s, 0.5, 4.45, 9.0, 0.5, [[("Test questions: ", True), ("Can it hide an offer the day after a customer misses a payment? Can a contact-centre agent see whether a caller was shown the offer?", False)]], size=10)

# ---------------------------------------------------------------- 21 C
s = slide("Each operational process needs five categories, and they differ from a platform's")
C = [("C1 Identity, ownership and authority", "Purpose · who does the work · what it is held to · owner · what the owner's agent may confirm · related processes"),
     ("C2 What triggers it", "Kinds of change that affect it · what is too small to matter · how it wants to be told · how early · signs it was missed"),
     ("C3 What readiness takes", "Material to update · people to prepare · what staff must see · effect on workload · time for each step · calendar · who confirms readiness"),
     ("C4 Rules and controls it carries", "Obligations · controls and evidence · what a change must not break · partner terms"),
     ("C5 Experience and judgment", "Past changes absorbed · what customers ask · questions already answered · the owner's questions · the owner's rules of thumb")]
for i, (h, b) in enumerate(C):
    y = 0.95 + i * 0.78
    box(s, 0.5, y, 3.0, 0.68, h, fill=GREEN, size=10)
    text(s, 3.6, y, 5.9, 0.68, [b], size=9, anchor=MSO_ANCHOR.MIDDLE)
note(s, "A platform is asked: can you do this? A process is asked: what does this change do to you, and what will it take for you to be ready?")

# ---------------------------------------------------------------- 22 C3 example
s = slide("\"What readiness takes\" is the heart of the conversation with a process owner")
table(s, 0.5, 0.95, 9.0, [0.24, 0.32, 0.44],
      [["Facet", "What it holds", "Example: contact-centre change readiness"],
       ["Material to update", "Scripts, guidance, letters, procedures", "Guidance article on loans; script for \"I saw an offer in my app\""],
       ["People to prepare", "Who, in what way, how many", "Briefing note for all staff; a 30-minute session for 200 lending specialists"],
       ["What staff must see", "Information needed during a call", "Whether this customer was shown the offer, and when"],
       ["Effect on workload", "How to estimate extra and longer calls", "About 15 extra calls per 1,000 customers shown, in the first two weeks"],
       ["Time for each step", "Measured times for each preparation", "Guidance article: five days. Specialist training: three weeks to schedule"],
       ["Calendar", "Training cycles, peaks, freezes", "No new training in January"],
       ["Who confirms readiness", "Who signs off, on what evidence", "Readiness lead, once guidance is live and attendance passes 90%"]],
      size=9, row_h=0.42, header_fill=GREEN)
text(s, 0.5, 4.45, 9.0, 0.5, [[("Test questions: ", True), ("For 400,000 customers, how many extra calls should we plan for? What is the latest date wording must be final for a 1 March launch?", False)]], size=10)

# ---------------------------------------------------------------- 23 D
s = slide("Context needs its own standards, tests and upkeep")
D = [("D1 A label on every item", "Source, how it was written, confirmed or not, expiry, disputed"),
     ("D2 The standard for an entry", "Required facets, where a fixed form helps and where free text is better, shared vocabulary, level of detail"),
     ("D3 Tests for the context", "Coverage · known-answer questions · replay of past initiatives · signals from use"),
     ("D4 Levels of readiness", "How complete an entry must be for the jobs that rely on it"),
     ("D5 Keeping it alive", "Who writes, who confirms, what triggers an update, learning from use, retiring")]
for i, (h, b) in enumerate(D):
    y = 0.95 + i * 0.78
    box(s, 0.5, y, 3.0, 0.68, h, fill=MID, size=10)
    text(s, 3.6, y, 5.9, 0.68, [b], size=10, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 24 readiness
s = slide("An entry only needs to be as complete as the jobs that rely on it")
table(s, 0.5, 1.0, 9.0, [0.2, 0.42, 0.38],
      [["Level", "What exists", "Jobs it can support"],
       ["1. Listed", "What it is and who owns it (B1 or C1)", "Rough checks of a concept (task 2); finding candidates (5.2)"],
       ["2. Described", "Adds what it can do and what it asks, or what triggers it and the rules it carries", "Checking requirements against the written record (5.3 to 5.6)"],
       ["3. Conversational", "Adds how to get changes, readiness needs and the owner's questions; passes known-answer tests", "Conversations with the owner's agent (tasks 6 and 7)"],
       ["4. Trusted to commit", "Passes replay tests; the owner has set what their agent may agree alone", "Commitments made agent to agent (8.2)"]],
      size=10, row_h=0.62)
text(s, 0.5, 4.3, 9.0, 0.6, ["This is how the effort avoids boiling the ocean: start each platform and process at the level its nearest jobs need, and raise it through use."], size=11)

# ---------------------------------------------------------------- 25 matrix
s = slide("Each task draws on different context, and the later tasks need the deepest entries")
hdr = ["Task", "Enterprise-wide (A)", "Platform (B)", "Process (C)"]
rows = [hdr,
        ["1. Frame the goal", "Direction, customers, initiative memory", "", ""],
        ["2. Choose concepts", "Initiative memory, enterprise map", "Identity", "Identity"],
        ["3. Shape the intent", "Customers, memory, heuristics, craft", "", "Experience"],
        ["4. Define requirements", "Rules and reviews, craft standards", "What it asks", "Rules it carries"],
        ["5. Find what it touches", "Enterprise map, rules, heuristics", "Identity, limits, what it asks", "Identity, triggers"],
        ["6. Engage the owners", "", "Limits, getting changes, experience", "Readiness, experience"],
        ["7. Choose the path", "Direction, heuristics", "Getting changes (times, calendar)", "Readiness (times, calendar)"],
        ["8. Agree and commit", "Initiative memory (write-back)", "Authority of the owner's agent", "Authority of the owner's agent"]]
table(s, 0.5, 0.95, 9.0, [0.22, 0.3, 0.26, 0.22], rows, size=9, row_h=0.4)
text(s, 0.5, 4.65, 9.0, 0.4, ["A first mapping, to be tested: a blank cell means the task does not rely on that level."], size=9, color=MID)

# ---------------------------------------------------------------- 26 questions
s = slide("We would like the room's view on these questions")
box(s, 0.5, 0.95, 4.35, 0.4, "On the jobs", fill=NAVY, size=12)
text(s, 0.5, 1.45, 4.35, 3.3,
     ["Which jobs are missing, and which do not belong?",
      "Where does it hurt most today?",
      "For which jobs do you disagree with who leads?",
      "What would we need to see before agents consult, and commit to, each other on our behalf?",
      "Where must a human expert stay involved even when an owner's agent exists?"],
     size=11, bullets=True, space=7)
box(s, 5.15, 0.95, 4.35, 0.4, "On the context", fill=GREEN, size=12)
text(s, 5.15, 1.45, 4.35, 3.3,
     ["How prescriptive should context guidelines be, and where does a strict form lose nuance?",
      "How much must be standard across platforms and processes?",
      "Who owns each kind, who confirms it, and what keeps it current when the owner gains little?",
      "How do we know it is good enough, and who writes the tests?",
      "How much can agents create from existing material, and how much must people write?",
      "Where do we start: one goal, one platform, one process?"],
     size=11, bullets=True, space=7)

prs.save("jobs-and-context-deck.pptx")
print("slides:", len(prs.slides))
