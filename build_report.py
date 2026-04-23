from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Page setup
section = doc.sections[0]
section.top_margin = Cm(2.54)
section.bottom_margin = Cm(2.54)
section.left_margin = Cm(2.54)
section.right_margin = Cm(2.54)

# Style setup
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
font.color.rgb = RGBColor(0x1c, 0x19, 0x17)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.15

# Heading styles
for level in range(1, 4):
    hs = doc.styles['Heading %d' % level]
    hs.font.name = 'Calibri'
    hs.font.color.rgb = RGBColor(0x1c, 0x19, 0x17)
    if level == 1:
        hs.paragraph_format.space_before = Pt(18)
    elif level == 2:
        hs.paragraph_format.space_before = Pt(14)
    else:
        hs.paragraph_format.space_before = Pt(10)
    hs.paragraph_format.space_after = Pt(6)

doc.styles['Heading 1'].font.size = Pt(20)
doc.styles['Heading 1'].font.bold = True
doc.styles['Heading 2'].font.size = Pt(14)
doc.styles['Heading 2'].font.bold = True
doc.styles['Heading 3'].font.size = Pt(12)
doc.styles['Heading 3'].font.bold = True
doc.styles['Heading 3'].font.italic = True

# --- TITLE ---
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.LEFT
run = title.add_run('Analysis: University GenAI Guidance 2026-27')
run.font.size = Pt(24)
run.font.bold = True
run.font.color.rgb = RGBColor(0x1c, 0x19, 0x17)
title.paragraph_format.space_after = Pt(4)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.LEFT
run = subtitle.add_run('Three-lens audit:  /kahneman  \u2192  /laurillard  \u2192  /popper')
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(0x78, 0x71, 0x6c)
run.font.italic = True
subtitle.paragraph_format.space_after = Pt(4)

meta = doc.add_paragraph()
run = meta.add_run('Document under review: v2 Draft_GenAI_Guidance_2627_consolidated.docx')
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(0xa8, 0xa2, 0x9e)
meta.paragraph_format.space_after = Pt(2)

meta2 = doc.add_paragraph()
run = meta2.add_run('Date: 23 April 2026')
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(0xa8, 0xa2, 0x9e)
meta2.paragraph_format.space_after = Pt(12)

def add_divider():
    div = doc.add_paragraph()
    div.paragraph_format.space_before = Pt(6)
    div.paragraph_format.space_after = Pt(6)
    run = div.add_run('\u2500' * 80)
    run.font.size = Pt(6)
    run.font.color.rgb = RGBColor(0xe7, 0xe5, 0xe4)

add_divider()

# --- SECTION 1: KAHNEMAN ---
doc.add_heading('1. Kahneman \u2014 Bias Audit', level=1)

doc.add_paragraph(
    'The guidance document reveals several cognitive biases operating in its design '
    'assumptions, likely inherited from sector consensus rather than tested against evidence.'
)

doc.add_heading('Substitution detected', level=3)
doc.add_paragraph(
    'The document repeatedly answers \u201chow should we regulate GenAI use?\u201d (an easier '
    'question) instead of \u201chow does GenAI change what students need to learn?\u201d (the harder, '
    'more important question). The tier system is a regulatory instrument, not a pedagogical '
    'one \u2014 it governs what students may do but says nothing about what they should understand '
    'about AI as a result. This is classic attribute substitution: the feeling of having addressed '
    'AI is produced by the regulation, but the substance of the learning opportunity is untouched.'
)

doc.add_heading('Anchoring to the misconduct frame', level=3)
doc.add_paragraph(
    'The document\u2019s centre of gravity is academic integrity \u2014 the longest substantive section '
    'covers \u201cuses that may constitute misconduct.\u201d This anchor shapes the entire document\u2019s '
    'tone: GenAI is treated primarily as a threat to be contained rather than a capability to be '
    'developed. The positive language in the introduction (\u201cencourages exploration,\u201d '
    '\u201cenhance teaching and learning\u201d) is structurally contradicted by the regulatory weight '
    'that follows it.'
)

doc.add_heading('WYSIATI \u2014 What You See Is All There Is', level=3)
doc.add_paragraph('The document is silent on several critical dimensions:')

bullets = [
    'No evidence is cited for any claim about GenAI\u2019s impact on learning outcomes.',
    'No data on how students currently use GenAI \u2014 the guidance regulates behaviour it has not measured.',
    'No acknowledgement of the speed at which the technology is changing \u2014 a tier system designed in 2026 may be obsolete by the time students encounter it.',
    'No consideration of what happens when GenAI becomes embedded in every application (browser, email, word processor), making \u201ctiers\u201d of permitted use practically unenforceable.'
]
for b in bullets:
    doc.add_paragraph(b, style='List Bullet')

doc.add_heading('Planning fallacy', level=3)
doc.add_paragraph(
    'The tier system assumes staff can reliably classify assessments into four tiers at design time '
    'and that students will consult the tier before starting work. The base rate for students reading '
    'assessment briefs carefully is low; the base rate for staff consistently applying a new '
    'classification system across hundreds of modules is lower. The outside view suggests this will '
    'produce inconsistency (noise), not clarity.'
)

doc.add_heading('Social proof', level=3)
doc.add_paragraph(
    'The endorsement of Microsoft Copilot as the \u201cUniversity-endorsed AI\u201d is presented without '
    'evidence that Copilot is pedagogically superior to alternatives. The Russell Group principles are '
    'referenced as further authority. Neither is tested; both function as social proof substituting '
    'for independent evaluation.'
)

add_divider()

# --- SECTION 2: LAURILLARD ---
doc.add_heading('2. Laurillard \u2014 Learning Design Evaluation', level=1)

doc.add_paragraph(
    'Evaluated against Laurillard\u2019s Conversational Framework, this guidance reveals a structural '
    'absence: it is a regulatory document that mentions learning but does not design for it.'
)

doc.add_heading('Learning type audit', level=3)
doc.add_paragraph(
    'The document touches on one learning type \u2014 Acquisition \u2014 in its references to Library '
    'resources and training packages. Students and staff are told to read about AI literacy. There is '
    'no provision for:'
)

missing = [
    ('Inquiry', 'students investigating how GenAI works, testing its limits, evaluating its outputs through structured exploration.'),
    ('Discussion', 'students articulating their understanding of when and why to use AI, debating ethical implications, or engaging in dialogue about the quality of AI outputs.'),
    ('Practice', 'iterative, feedback-rich activities where students use GenAI, receive feedback on their use, and refine their approach.'),
    ('Collaboration', 'students working together with AI tools and critiquing each other\u2019s AI-assisted work.'),
    ('Production', 'students creating artefacts that demonstrate their AI literacy (not just complying with tier rules).')
]
for label, desc in missing:
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(label + ' \u2014 ')
    run.bold = True
    p.add_run(desc)

doc.add_paragraph(
    'The document\u2019s learning model is therefore 100% acquisition, 0% everything else \u2014 precisely '
    'the pathology Laurillard\u2019s framework is designed to diagnose.'
)

doc.add_heading('Broken discursive cycle', level=3)
doc.add_paragraph(
    'The guidance flows one way: institution \u2192 student. There is no mechanism for students to '
    'articulate their understanding back, for staff to adapt based on student conceptions, or for the '
    'learning conversation to iterate. The tier system is a broadcast, not a dialogue.'
)

doc.add_heading('The fundamental gap', level=3)
doc.add_paragraph(
    'The document states that \u201cdeveloping staff and student literacy with Generative AI is of '
    'paramount importance\u201d \u2014 but provides no learning design for achieving this. It defines AI '
    'literacy but delegates its development to linked Library resources. The guidance itself does no '
    'teaching. This is the equivalent of a university declaring critical thinking is essential and then '
    'providing only a code of conduct about thinking.'
)

add_divider()

# --- SECTION 3: POPPER ---
doc.add_heading('3. Popper \u2014 Testability of Claims', level=1)

doc.add_paragraph(
    'The guidance makes several empirical-sounding claims. Tested against Popper\u2019s framework, '
    'most are unfalsifiable as stated.'
)

# Claims table
table = doc.add_table(rows=5, cols=3)
table.style = 'Light Shading Accent 1'
table.autofit = True

headers = ['Claim', 'Falsifiable?', 'Verdict']
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = h
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True
            run.font.size = Pt(9)

rows_data = [
    (
        '\u201cThe technology has the potential to enhance teaching and learning\u201d',
        'No \u2014 \u201chas the potential\u201d is compatible with any outcome',
        'Unfalsifiable aspiration. Sharpen to: \u201cIn subjects X, Y, GenAI-assisted activities produce measurably better outcomes on [metric]\u201d'
    ),
    (
        '\u201cEnhance, don\u2019t replace. GenAI is not a substitute for original thought\u201d',
        'Partially \u2014 \u201coriginal thought\u201d is undefined',
        'Ad hoc risk: will be applied post hoc to justify whatever the institution has already decided'
    ),
    (
        'Tier system \u201callows students to maximise GenAI literacy while maintaining assessment validity\u201d',
        'No \u2014 no metric for literacy or validity is specified',
        'Untested assertion. Needs: operational definitions, pre-specified success criteria, pilot data'
    ),
    (
        '\u201cFrivolous use of the technology should be avoided\u201d',
        'No \u2014 \u201cfrivolous\u201d is subjective and undefined',
        'Normative commitment presented as guidance. Legitimate as a value, not as a testable principle'
    )
]
for i, (c1, c2, c3) in enumerate(rows_data):
    row = table.rows[i + 1]
    for j, text in enumerate([c1, c2, c3]):
        cell = row.cells[j]
        cell.text = text
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(9)

doc.add_paragraph('')

doc.add_paragraph(
    'Overall verdict: The guidance is built on unfalsifiable aspirations and untested assumptions. '
    'No claim in the document has been subjected to, or even designed for, empirical testing.'
)

add_divider()

# --- RECOMMENDATIONS ---
doc.add_heading('Synthesis: Three Recommendations', level=1)

recs = [
    (
        '1. Design for learning, not just compliance.',
        'The guidance regulates AI use but does not teach AI literacy. Build structured learning '
        'activities (inquiry, practice, discussion, production) into the curriculum rather than '
        'delegating literacy development to linked resources. Use the Laurillard framework to audit '
        'whether the proposed activities actually complete the learning conversation.'
    ),
    (
        '2. Test the tier system before institutionalising it.',
        'The tier framework is an untested intervention. Pilot it, measure its effects on both student '
        'AI literacy and assessment validity, and specify in advance what results would cause you to '
        'revise it. Apply reference-class forecasting: what has happened at other institutions that '
        'introduced similar classification systems?'
    ),
    (
        '3. Replace unfalsifiable principles with testable commitments.',
        'Convert \u201cenhance, don\u2019t replace\u201d into operational definitions with measurable '
        'indicators. Convert \u201cresponsible use\u201d into specific, observable criteria. The current '
        'principles sound good but guide nothing \u2014 they are compatible with any outcome and '
        'therefore constrain no decision.'
    )
]

for rec_title, rec_body in recs:
    p = doc.add_paragraph()
    run = p.add_run(rec_title)
    run.bold = True
    run.font.size = Pt(11)
    doc.add_paragraph(rec_body)

# Footer
doc.add_paragraph('')
footer = doc.add_paragraph()
footer.alignment = WD_ALIGN_PARAGRAPH.LEFT
run = footer.add_run('Analysis produced using Think \u2014 Structured Thinking Skills for Claude Code')
run.font.size = Pt(8)
run.font.color.rgb = RGBColor(0xa8, 0xa2, 0x9e)
run.font.italic = True
footer.add_run('\n')
run2 = footer.add_run('Frameworks applied: Kahneman (bias audit), Laurillard (learning design evaluation), Popper (testability of claims)')
run2.font.size = Pt(8)
run2.font.color.rgb = RGBColor(0xa8, 0xa2, 0x9e)
run2.font.italic = True

doc.save('GenAI_Guidance_Analysis.docx')
print('Done - saved GenAI_Guidance_Analysis.docx')
