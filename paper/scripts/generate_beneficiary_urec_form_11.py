# -*- coding: utf-8 -*-
"""
Generate PUP UREC Form No. 11 (Informed Consent Form) specifically tailored for
the Transport Beneficiaries: PUJ Drivers, Fleet Dispatchers, and MAVANODA Cooperative Officers.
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
    p_first = cell.paragraphs[0]
    p_first.text = ""
    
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
    out_path_root = "UREC-Form-11-Informed-Consent-Form-Beneficiaries.docx"
    out_path_mirror = os.path.join("paper", "manuscripts", "FLOWJEEP_UREC_Form_11_Informed_Consent_Form_Beneficiaries.docx")
    
    # Load base template
    doc = docx.Document(template_path)
    table = doc.tables[0]
    
    # Row 0: Title of Research Study
    set_cell_text(table.rows[0].cells[1], [
        ("FLOWJEEP: A MACHINE LEARNING-BASED REAL-TIME JEEPNEY TRACKING AND PASSENGER LOAD PREDICTION SYSTEM WITH COMMUTER DEMAND MAPPING", "")
    ], font_size=10.0, space_after=2)
    table.rows[0].cells[1].paragraphs[0].runs[0].font.bold = True

    # Row 1-4: Researchers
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

    # Row 8: Background (Target Beneficiary Recruitment)
    bg_paragraphs = [
        "Participants for this informed consent group comprise the primary operational beneficiaries of this research study: licensed public utility jeepney (PUJ) drivers, terminal fleet dispatchers, and cooperative management officers of the Malinta-Novaliches Transport Service Cooperative (MAVANODA) operating along the 9.2-kilometer franchise corridor between Valenzuela City and Quezon City via General Luis Street.",
        "Recruitment will be conducted through formal institutional partnership with MAVANODA cooperative leadership following an informational orientation briefing held at the cooperative terminal office (Valenzuela Malinta Terminal / Novaliches Bayan Plaza). PUJ drivers operating both traditional and modernized paratransit units under the boundary system will be invited to participate. Participation is entirely voluntary, and non-participation will have no effect on the driver's cooperative membership, vehicle franchise, route queuing priority, or daily dispatch schedule."
    ]
    set_cell_text(table.rows[8].cells[1], bg_paragraphs, font_size=10.0, space_after=4)

    # Row 9: Purpose of the Study (Beneficiary & Operator Perspective)
    purpose_paragraphs = [
        "The purpose of this study is to design, develop, and evaluate FlowJeep, an intelligent paratransit fleet monitoring and passenger demand management platform engineered specifically to alleviate the daily socio-economic challenges experienced by jeepney drivers and transport cooperatives under the traditional boundary system. Currently, jeepney operators and drivers endure unpredictable passenger demand, severe terminal bunching, substantial revenue losses from empty cruising ('patok') along congested arterial roads (MacArthur Highway and General Luis Street), and daily cash deductions for informal terminal barker fees.",
        "FlowJeep provides transport beneficiaries with digital operational tools: an automated on-board passenger counter (combining directional infrared sensors and doorway camera verification), live satellite GPS tracking, proactive roadside commuter pickup signaling ('I Am Waiting'), and a centralized cooperative dispatch radar. This allows drivers to anticipate passenger demand along the route and enables cooperatives to coordinate vehicle headways systematically.",
        "All data gathered will be used exclusively for an undergraduate engineering design thesis in partial fulfillment of the requirements for the degree of Bachelor of Science in Computer Engineering at the Polytechnic University of the Philippines (PUP), Sta. Mesa, Manila. The researchers declare that there is no personal, commercial, or financial conflict of interest in conducting this investigation."
    ]
    set_cell_text(table.rows[9].cells[1], purpose_paragraphs, font_size=10.0, space_after=4)

    # Row 10: Procedures of the Study (Beneficiary / Driver / Dispatcher Workflow)
    proc_paragraphs = [
        "If you agree to participate in this study as a transport beneficiary (driver, dispatcher, or cooperative officer), you will be involved in the following collaborative activities:",
        ("1. On-Board Prototype Installation (for Participating PUJ Drivers): ", "A non-invasive, low-voltage FlowJeep on-board vehicle unit will be mounted securely to the ceiling header/doorway of your assigned vehicle. The unit taps directly into the vehicle's 12V DC power supply via an inline 3A waterproof automotive blade fuse and a latching rocker switch, requiring no alteration to the vehicle's engine, mechanical linkages, or structural integrity."),
        ("2. In-Cabin Telematics & Navigation Testing (for Drivers): ", "During active or simulated transit runs along the Malinta–Novaliches corridor, you will test the driver-assist interface on a dashboard-mounted smartphone/tablet. The display presents real-time cabin passenger occupancy (e.g., 18/22 seats) and alerts you to advance roadside commuter waiting signals along your immediate trajectory. For road safety, you are instructed to view the display only when stopped at designated boarding zones, passenger drop-off points, or traffic signals."),
        ("3. Dispatch Console Evaluation (for Dispatchers and Cooperative Officers): ", "Cooperative dispatchers will evaluate the web-based fleet monitoring radar at the terminal station, tracking real-time vehicle locations, travel velocities, passenger occupancy, and corridor demand heatmaps."),
        ("4. Usability Survey & Structured Feedback: ", "Following field testing, you will be requested to complete an evaluation questionnaire assessing the system's operational usefulness, display clarity under bright sunlight, system responsiveness, and practical impact on daily driving and dispatching. The survey comprises 25 structured Likert-scale questions and takes approximately 15 minutes to complete. An optional structured interview (10–15 minutes) will be conducted with cooperative officers to gather qualitative feedback on long-term cooperative adoption.")
    ]
    set_cell_text(table.rows[10].cells[1], proc_paragraphs, font_size=10.0, space_after=4)

    # Row 11: Benefits (Direct Tangible Benefits & Institutional Sustainability)
    benefit_paragraphs = [
        ("Direct Economic and Operational Benefits to Drivers: ", "Participating drivers will directly benefit from: (a) Fuel Savings from Cruising Reduction: Real-time passenger demand visibility eliminates random empty cruising along General Luis Street and MacArthur Highway, saving an estimated 2.5 to 3.0 liters of diesel daily (worth approximately PHP 175.00/day); (b) Reduced Terminal Barker Fees: Direct commuter waiting signals allow drivers to pick up passengers along the corridor with reduced dependence on informal terminal barkers, saving an estimated PHP 50.00/day; and (c) Higher Seat Turnover & Take-Home Pay: Optimizing intermediate passenger boardings increases daily fare revenues. As established in the project's Cost-Benefit Analysis (CBA), participating drivers achieve an estimated net financial dividend of over PHP 6,700.00 in additional monthly take-home income."),
        ("Institutional Benefits to MAVANODA Transport Cooperative: ", "Provides real-time fleet surveillance, transparent vehicle spacing to eliminate headway bunching, and digitized operational audit logs supporting cooperative compliance under the Department of Transportation's (DOTr) Omnibus Franchising Guidelines (OFG) and the Public Utility Vehicle Modernization Program (PUVMP)."),
        ("Global Policy and Scientific Alignment: ", "Directly advances United Nations Sustainable Development Goals: SDG 9 (Industry, Innovation, and Infrastructure), SDG 11 (Sustainable Cities and Communities), SDG 12 (Responsible Consumption through fuel conservation), and SDG 13 (Climate Action through reduced paratransit vehicular emissions).")
    ]
    set_cell_text(table.rows[11].cells[1], benefit_paragraphs, font_size=10.0, space_after=4)

    # Row 12: Risks and Mitigations (Driving Safety, Electrical Safety, Confidentiality)
    risk_paragraphs = [
        "This research study involves minimal physical, occupational, legal, or psychological risks, no greater than standard paratransit driving and fleet administration:",
        ("1. Driving Distraction Risk: ", "Glancing at digital screens while driving could divert driver attention. Mitigation: The driver interface is engineered specifically for transit conditions with high-contrast, glanceable numerical telemetry (large typography >24pt) requiring no manual touch interaction while the vehicle is in motion. Drivers are formally instructed during pre-test orientation to view the display strictly when the vehicle is stationary at designated stops or stopped in traffic."),
        ("2. Electrical and Mechanical Vehicle Safety: ", "Tapping vehicle electrical power could raise concerns regarding vehicle battery drainage or short circuits. Mitigation: The prototype incorporates multi-tier automotive circuit protection: a 3A fast-acting inline automotive blade fuse, a 1.5KE27CA bidirectional TVS diode clamping inductive voltage spikes up to 40V, a 1N5408 reverse-polarity diode, and a heavy-duty latching rocker switch (SW1) enabling manual power disconnection during overnight layovers. The unit operates strictly on low-voltage 12V/5V DC and draws less than 500mA average current, posing zero risk to the vehicle alternator or starter battery."),
        ("3. Surveillance and Professional Discomfort: ", "Drivers may feel concerned that GPS tracking could be used for punitive disciplinary monitoring. Mitigation: GPS and speed telemetry are collected strictly for academic system evaluation, headway optimization, and transit research. Telemetry records will not be used for disciplinary actions, and individual driving metrics will be anonymized using research identification codes (e.g., DRV-001).")
    ]
    set_cell_text(table.rows[12].cells[1], risk_paragraphs, font_size=10.0, space_after=4)

    # Row 13: Cost of Participation
    cost_paragraphs = [
        "Participation in this research study involves absolutely no monetary cost or financial expense to the participating drivers, vehicle owners, or MAVANODA cooperative. All prototype hardware, mounting brackets, electrical harnesses, data subscriptions, and testing tablets/smartphones are provided and funded entirely by the research team."
    ]
    set_cell_text(table.rows[13].cells[1], cost_paragraphs, font_size=10.0, space_after=4)

    # Row 14: Payment or Remuneration
    payment_paragraphs = [
        "Participation in the study is voluntary. To compensate participating PUJ drivers for their dedicated vehicle operating time and participation during field trials, each participating driver will receive:",
        ("1. Fuel & Operating Compensation: ", "A dedicated fuel and time compensation allowance (PHP 150.00 to PHP 200.00 per dedicated evaluation session) to fully cover any operational fuel consumed during testing;"),
        ("2. Complimentary Refreshments: ", "Complimentary meal and refreshment packs during briefing and field observation sessions; and"),
        ("3. Institutional Certificate of Appreciation: ", "An official Certificate of Appreciation issued by the Department of Computer Engineering, College of Engineering, Polytechnic University of the Philippines, recognizing the driver and cooperative's essential contribution to engineering research and public transit modernization."),
        "If a driver or dispatcher chooses to withdraw from the evaluation before completing the survey, they will still retain all provided refreshments, allowances, and certificates without deduction or penalty."
    ]
    set_cell_text(table.rows[14].cells[1], payment_paragraphs, font_size=10.0, space_after=4)

    # Row 15: Confidentiality & Data Privacy
    conf_paragraphs = [
        "In strict compliance with Republic Act No. 10173 (Data Privacy Act of 2012) and PUP University Research Ethics Committee (PUP-REC) protocols:",
        ("1. De-Identification of Fleet & Driver Data: ", "All participating drivers, dispatchers, and vehicle units will be assigned anonymous research identifiers (e.g., DRV-001, UNIT-001, DISP-001). Driver full names, personal phone numbers, and driver's license numbers will not appear in the thesis manuscript, published datasets, or conference presentations."),
        ("2. Secure Data Storage: ", "Raw telematics logs, GPS coordinate traces, and survey responses will be stored in an encrypted, password-protected database (Firebase RTDB / secure cloud storage) accessible exclusively by the four designated student researchers and the project adviser. Physical survey forms will be stored in a locked filing cabinet at the Department of Computer Engineering."),
        ("3. Data Retention and Disposal: ", "In compliance with PUP-REC regulations, all research data will be securely preserved for a maximum period of three (3) years post-defense, after which digital logs will be purged and physical forms shredded."),
        ("4. Dissemination to Beneficiaries: ", "Comprehensive summary findings, including vehicle fuel savings, headway consistency improvements, and commuter demand patterns, will be shared directly with MAVANODA cooperative officers to support their future fleet dispatch planning and route rationalization.")
    ]
    set_cell_text(table.rows[15].cells[1], conf_paragraphs, font_size=10.0, space_after=4)

    # Row 16: Voluntary Participation & Right to Withdraw
    vol_paragraphs = [
        "Your participation in this research study is completely voluntary. You have the full right to decide whether or not to participate, and you may withdraw your consent and discontinue participation at any time without giving a reason, without penalty, and without any adverse effect on your employment, cooperative membership, vehicle franchise, or relationship with MAVANODA or the Polytechnic University of the Philippines.",
        "If you choose to withdraw during the testing phase, your vehicle hardware will be cleanly uninstalled without damage, and any individual survey responses or driver logs will be immediately deleted upon request. Once survey data have been aggregated and anonymized for final thesis publication, individual retrospective extraction will no longer be possible. For questions or to exercise your rights, you may contact the lead researcher, Aldrian P. Cabaccan, at +63 945 618 2396 or apcabaccan@iskolarngbayan.pup.edu.ph."
    ]
    set_cell_text(table.rows[16].cells[1], vol_paragraphs, font_size=10.0, space_after=4)

    # Update Participant Signature Label in Paragraph 13
    for p in doc.paragraphs:
        if "Signature over Printed Name of Participant" in p.text:
            p.text = p.text.replace(
                "Signature over Printed Name of Participant",
                "Signature over Printed Name of Participant (Driver / Operator / Cooperative Officer)"
            )
            for r in p.runs:
                r.font.name = "Century Gothic"
                r.font.size = Pt(10)

    # Save to root and mirror
    doc.save(out_path_root)
    print(f"Successfully generated Beneficiary Informed Consent Form: {out_path_root}")
    
    shutil.copy2(out_path_root, out_path_mirror)
    print(f"Successfully synchronized to mirror: {out_path_mirror}")

if __name__ == '__main__':
    main()
