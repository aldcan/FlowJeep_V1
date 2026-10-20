# -*- coding: utf-8 -*-
"""
Fill PUP UREC Form No. 11 (Informed Consent Form) for FLOWJEEP.
Populates all placeholder cells in Table 1 with comprehensive, professional,
and academically rigorous details directly gathered from the revised manuscript.
"""

import os
import shutil
import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL

def set_cell_text(cell, text_blocks, font_name="Century Gothic", font_size=10.0, line_spacing=1.15, space_after=4):
    """
    Clears existing text and adds formatted paragraphs.
    text_blocks can be a list of strings (paragraphs) or tuples (bold_prefix, text).
    """
    # Clear existing paragraphs except the first one
    p_first = cell.paragraphs[0]
    p_first.text = ""
    
    # Remove any extra paragraphs in cell
    for p in cell.paragraphs[1:]:
        p._p.getparent().remove(p._p)
        
    for idx, block in enumerate(text_blocks):
        if idx == 0:
            p = cell.paragraphs[0]
        else:
            p = cell.add_paragraph()
            
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        
        if isinstance(block, tuple):
            prefix, body = block
            if prefix:
                r_pre = p.add_run(prefix)
                r_pre.font.name = font_name
                r_pre.font.size = Pt(font_size)
                r_pre.font.bold = True
                r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            if body:
                r_body = p.add_run(body)
                r_body.font.name = font_name
                r_body.font.size = Pt(font_size)
                r_body.font.bold = False
                r_body.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        else:
            r = p.add_run(block)
            r.font.name = font_name
            r.font.size = Pt(font_size)
            r.font.bold = False
            r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

def main():
    template_path = os.path.join("paper", "manuscripts", "UREC-Form-11-Informed-Consent-Form-1 (1).docx")
    backup_path = os.path.join("paper", "manuscripts", "UREC-Form-11-Informed-Consent-Form-1 (1)_backup.docx")
    
    if not os.path.exists(backup_path):
        shutil.copy2(template_path, backup_path)
        print(f"Created backup of UREC Form 11: {backup_path}")
        
    doc = docx.Document(template_path)
    table = doc.tables[0]
    
    # Row 0: Title of Research Study
    # Keep title, ensure formatting
    set_cell_text(table.rows[0].cells[1], [
        ("FLOWJEEP: A MACHINE LEARNING-BASED REAL-TIME JEEPNEY TRACKING AND PASSENGER LOAD PREDICTION SYSTEM WITH COMMUTER DEMAND MAPPING", "")
    ], font_size=10.0, space_after=2)
    table.rows[0].cells[1].paragraphs[0].runs[0].font.bold = True

    # Row 1-4: Researchers (Clean up Montañez and ensure names)
    set_cell_text(table.rows[1].cells[1], ["Cabaccan, Aldrian P. (Project Leader)"], font_size=10.0, space_after=2)
    set_cell_text(table.rows[2].cells[1], ["Cerezo, Ranzel T."], font_size=10.0, space_after=2)
    set_cell_text(table.rows[3].cells[1], ["Deciembre, Sarah Shumelle C."], font_size=10.0, space_after=2)
    set_cell_text(table.rows[4].cells[1], ["Montañez, Andrei Chayne D."], font_size=10.0, space_after=2)
    table.rows[4].cells[0].text = "Researcher/s"
    table.rows[4].cells[0].paragraphs[0].runs[0].font.name = "Century Gothic"
    table.rows[4].cells[0].paragraphs[0].runs[0].font.size = Pt(10)
    table.rows[4].cells[0].paragraphs[0].runs[0].font.bold = True

    # Row 6: Cellphone number
    set_cell_text(table.rows[6].cells[1], [
        ("+63 945 618 2396  /  +63 992 495 9748", "")
    ], font_size=10.0, space_after=2)

    # Row 7: Email address
    set_cell_text(table.rows[7].cells[1], [
        ("apcabaccan@iskolarngbayan.pup.edu.ph  /  flowjeep.research@gmail.com", "")
    ], font_size=10.0, space_after=2)

    # Row 8: Background
    # State how the participants/respondents will be recruited
    bg_paragraphs = [
        "Participants for this research study comprise daily commuters, public utility jeepney (PUJ) drivers, and fleet dispatchers operating along the 9.2-kilometer franchise corridor from Malinta (Valenzuela City) to Novaliches (Quezon City) via General Luis Street.",
        "Daily commuter participants (n = 240, derived using Slovin's formula from daily corridor ridership) will be recruited through voluntary purposive sampling at major roadside transit terminals, designated passenger boarding shelters (Valenzuela Malinta Terminal, Paso de Blas / NLEX interchange, Bagbaguin, Kaybiga, and Novaliches Bayan Plaza), and via public notices distributed through student and commuter transit forums. Participating PUJ drivers and cooperative dispatchers will be recruited through formal coordination and institutional endorsement with the partner transport service entity, the Malinta-Novaliches Transport Service Cooperative (MAVANODA). Participation is entirely voluntary, and recruitment involves no academic, professional, financial, or transport service coercion."
    ]
    set_cell_text(table.rows[8].cells[1], bg_paragraphs, font_size=10.0, space_after=4)

    # Row 9: Purpose of the Study
    purpose_paragraphs = [
        "The purpose of this study is to design, develop, and evaluate FlowJeep, an intelligent paratransit monitoring and passenger demand mapping platform designed to modernize public utility jeepneys (PUJs) along the Malinta–Novaliches corridor. Public transport in Metro Manila often suffers from long, unpredictable passenger wait times and overcrowded vehicles because commuters cannot see where incoming jeepneys are or how many seats are left, while drivers cannot predict passenger demand along the road. FlowJeep addresses this by combining low-cost sensors (infrared and doorway camera) to automatically count passengers, satellite GPS to track vehicle positions, and machine learning to forecast passenger crowding.",
        "All data gathered in this study will be used exclusively for an undergraduate engineering design thesis in partial fulfillment of the requirements for the degree of Bachelor of Science in Computer Engineering at the Polytechnic University of the Philippines (PUP), Sta. Mesa, Manila. The researchers declare that there is no personal, commercial, or financial conflict of interest in conducting this investigation."
    ]
    set_cell_text(table.rows[9].cells[1], purpose_paragraphs, font_size=10.0, space_after=4)

    # Row 10: Procedures of the Study
    proc_paragraphs = [
        "If you agree to take part in this research study, you will be invited to participate in the following evaluation activities:",
        ("1. For Commuters: ", "You will be requested to evaluate the FlowJeep Commuter Web/Mobile Application using your own smartphone (or a test smartphone provided by the researchers). You will test the application's core features: viewing approaching jeepney positions on the live corridor map, inspecting real-time seat availability gauges, checking 7-day crowding forecasts, and submitting a test pickup broadcast using the 'I Am Waiting' feature. Following hands-on testing, you will complete an evaluation survey rating the system's usability and performance based on the ISO/IEC 25010 software product quality standard and the Technology Acceptance Model (TAM). The questionnaire consists of 25 structured Likert-scale questions and takes approximately 10 to 15 minutes to complete."),
        ("2. For Jeepney Drivers and Cooperative Dispatchers: ", "You will be oriented on the vehicle-mounted tracking unit and the dispatcher fleet monitoring console. You will test the real-time passenger counter display and the dispatcher tracking radar, followed by completing a 15-minute structured usability questionnaire evaluating system readability under daylight road conditions, tracking latency, and operational usefulness."),
        ("3. General Note on Testing: ", "The study involves no invasive physical examinations, medical trials, or disruptive road experiments. Passive passenger counting during active jeepney trips is performed autonomously by the vehicle hardware without requiring manual commuter action or facial identification.")
    ]
    set_cell_text(table.rows[10].cells[1], proc_paragraphs, font_size=10.0, space_after=4)

    # Row 11: Benefits
    benefit_paragraphs = [
        ("Direct Benefits to Participants: ", "Participating commuters will directly experience transit technology capable of eliminating arrival uncertainty, reducing roadside wait times, and preventing boarding overcrowded vehicles. PUJ drivers and transport cooperative officers will benefit from digital tools that reduce wasteful cruising fuel consumption, minimize terminal dispatch friction, and enhance daily operational revenues."),
        ("Benefits to Science and Society: ", "This study generates practical engineering evidence on low-cost IoT edge sensing, sensor fusion (infrared and computer vision), and lightweight machine learning regression tailored to informal public transit fleets in developing nations. The findings directly support national public transit modernization under the Public Utility Vehicle Modernization Program (PUVMP) and advance United Nations Sustainable Development Goals: SDG 9 (Industry, Innovation, and Infrastructure), SDG 11 (Sustainable Cities and Communities), SDG 12 (Responsible Consumption and Production), and SDG 13 (Climate Action).")
    ]
    set_cell_text(table.rows[11].cells[1], benefit_paragraphs, font_size=10.0, space_after=4)

    # Row 12: Risks
    risk_paragraphs = [
        "This research study involves minimal physical, psychological, social, and legal risks, presenting no greater discomfort than ordinary daily smartphone use or public transit commuting:",
        ("1. Minor Inconvenience or Survey Fatigue: ", "Answering the 10-to-15 minute questionnaire may cause brief inconvenience. Mitigation: Participants are informed that participation is self-paced, questions may be skipped, and the survey can be paused or discontinued at any point without penalty."),
        ("2. Digital Eye Strain: ", "Testing the mobile application on a digital screen may cause mild visual fatigue. Mitigation: The FlowJeep user interface is engineered with high-contrast color palettes, large typography (>16pt), and clean layouts complying with mobile accessibility guidelines."),
        ("3. Privacy Concerns: ", "Participants may feel concern regarding vehicle camera snapshots or geographic tracking. Mitigation: In strict compliance with Republic Act No. 10173 (Data Privacy Act of 2012), all passenger counting is completely anonymous. The overhead camera only detects doorway bounding boxes to count boarding bodies—it performs no facial recognition, records no biometric data, and purges all doorway frames from temporary memory within 24 hours. The 'I Am Waiting' feature collects only anonymous roadside coordinate pins without storing telephone numbers, user names, or commuter travel logs.")
    ]
    set_cell_text(table.rows[12].cells[1], risk_paragraphs, font_size=10.0, space_after=4)

    # Row 13: Cost of Participation
    cost_paragraphs = [
        "Participation in this research study involves absolutely no financial cost or expense to the participants. All research materials, questionnaires, mobile application interfaces, and cellular mobile data connectivity consumed during evaluation sessions will be fully provided and covered by the research team."
    ]
    set_cell_text(table.rows[13].cells[1], cost_paragraphs, font_size=10.0, space_after=4)

    # Row 14: Payment or Remuneration
    payment_paragraphs = [
        "Participation in this study is voluntary. To convey sincere appreciation for the participants' time and cooperation, commuter respondents who complete the evaluation survey will be provided with light refreshments and a token mobile internet load voucher (valued at PHP 50.00) to compensate for any incidental personal connectivity during testing. Participating jeepney drivers and transport cooperative officers will be provided with light snacks and formal cooperative certificates of appreciation.",
        "In the event that a participant decides to withdraw from the study prior to finishing the questionnaire, they will still retain the provided token refreshment or mobile load without penalty, deduction, or forfeiture."
    ]
    set_cell_text(table.rows[14].cells[1], payment_paragraphs, font_size=10.0, space_after=4)

    # Row 15: Confidentiality
    conf_paragraphs = [
        "In strict compliance with Republic Act No. 10173 (Data Privacy Act of 2012) and the ethical guidelines of the PUP University Research Ethics Committee (PUP-REC):",
        ("1. Anonymity and De-Identification: ", "All survey questionnaires will be coded using anonymous respondent identification numbers (e.g., COM-001, DRV-001). No personal identifying details (such as full names, residential addresses, or personal contact numbers) will appear on evaluation forms, data spreadsheets, or published manuscript sections."),
        ("2. Data Access and Storage: ", "Access to raw evaluation responses is strictly restricted to the four student researchers and the project adviser (Dr. Arvin R. De La Cruz). All digital evaluation data will be stored on an encrypted, password-protected cloud repository (Google Drive / Firebase) protected by two-factor authentication. Any hard-copy survey sheets will be kept in a locked filing cabinet in the Department of Computer Engineering."),
        ("3. Data Retention and Disposal: ", "In accordance with PUP-REC regulations, all gathered research records will be securely retained for a maximum of three (3) years following thesis defense and graduation, after which digital records will be permanently deleted and hard copies shredded."),
        ("4. Dissemination of Results: ", "The aggregate findings of this study will be presented to MAVANODA cooperative leadership, shared with commuter participants through an executive summary bulletin, and published in the PUP Institutional Repository and academic engineering conference proceedings. No individual responses will ever be identifiable in published reports.")
    ]
    set_cell_text(table.rows[15].cells[1], conf_paragraphs, font_size=10.0, space_after=4)

    # Row 16: Voluntary Participation
    vol_paragraphs = [
        "Your participation in this research study is entirely voluntary. You have the absolute right to decide whether or not to take part. If you decide to participate, you remain free to withdraw your consent and discontinue participation at any time without giving a reason, without penalty, and without loss of any entitled benefits.",
        "If you decide to withdraw during the evaluation session, your responses will be immediately destroyed and excluded from the study. Please note that once survey data have been fully anonymized, aggregated, and compiled into statistical tables for final thesis publication, retrospective data withdrawal will no longer be technically possible as individual survey responses cannot be distinguished. If you have questions or wish to exercise your right to withdraw, you may contact the lead researcher, Aldrian P. Cabaccan, at +63 945 618 2396 or apcabaccan@iskolarngbayan.pup.edu.ph."
    ]
    set_cell_text(table.rows[16].cells[1], vol_paragraphs, font_size=10.0, space_after=4)

    # Save to original template path
    doc.save(template_path)
    print(f"Successfully filled and saved UREC Form 11: {template_path}")

    # Mirror to root directory and dedicated filename
    root_form11 = "UREC-Form-11-Informed-Consent-Form-1 (1).docx"
    shutil.copy2(template_path, root_form11)
    print(f"Copied to root: {root_form11}")

    dedicated_name = os.path.join("paper", "manuscripts", "FLOWJEEP_UREC_Form_11_Informed_Consent_Form.docx")
    shutil.copy2(template_path, dedicated_name)
    print(f"Saved dedicated copy: {dedicated_name}")

if __name__ == '__main__':
    main()
