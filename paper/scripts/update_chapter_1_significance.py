# -*- coding: utf-8 -*-
"""
Update Section 1.3 (Significance of the Study) and Section 1.4 (Scope and Limitations)
in paper/manuscripts/Chapter_1_Final_v2 (1).docx.
Embeds comprehensive target market/beneficiary validation and UN SDG alignments,
directly addressing Panel Member 1 (Feedback 1: Target Validation needs clarity)
and Panel Member 2 (Feedback 6: Include SDG Goals).
"""

import os
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

DOCX_PATH = os.path.abspath(r"paper\manuscripts\Chapter_1_Final_v2 (1).docx")

doc = Document(DOCX_PATH)

# Find P569 (Limitations) and P570 (Significance of the Study)
p_sig_idx = None
for idx, p in enumerate(doc.paragraphs):
    if p.text.strip() == "Significance of the Study":
        p_sig_idx = idx
        break

if p_sig_idx is None:
    print("Error: 'Significance of the Study' heading not found!")
    exit(1)

print(f"Found 'Significance of the Study' at paragraph index: {p_sig_idx}")

# Also check P569 before significance
p_lim = doc.paragraphs[p_sig_idx - 1]
if "Several physical constraints limit the study scope" in p_lim.text:
    # Update limitations text to eliminate the invalid signal limitation
    p_lim.text = (
        "Several physical and operational conditions define the study scope. The research team collects evaluation metrics "
        "along the 9.2-kilometer Malinta to Novaliches road corridor, reflecting the specific road geometries, bottleneck nodes, "
        "and passenger boarding behaviors of this arterial route. Two instrumented vehicles constrain initial empirical training records "
        "to ten thousand trip segments, requiring synthetic bootstrap calibration to initialize early model weights before local field data accumulates. "
        "While cellular signal attenuation occurs in dense road pockets and beneath highway overpasses along General Luis Street, "
        "this condition is actively mitigated through an edge-level non-volatile flash ring buffer (caching up to 1,000 transit events on the ESP32) "
        "paired with client-side local caching and dead-reckoning ETA extrapolation, ensuring that counting and tracking continue without data loss during connectivity dropouts. "
        "Commuter demand markers rely on passengers interacting with the responsive web application, establishing an active user-driven sample of corridor demand. "
        "Urban building facades introduce multi-path satellite reflections, which the system corrects via Haversine filtering and road snapping. "
        "Dense boarding rushes where multiple passengers enter simultaneously are resolved through dual-stage infrared and camera sensor fusion. "
        "Finally, field observation schedules confine physical validation to designated dry and wet season operational windows within the academic calendar."
    )
    p_lim.paragraph_format.line_spacing = 1.5
    for run in p_lim.runs:
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)

# Find Definition of Terms heading to know where Significance ends
p_def_idx = None
for idx in range(p_sig_idx + 1, len(doc.paragraphs)):
    if doc.paragraphs[idx].text.strip() == "Definition of Terms":
        p_def_idx = idx
        break

if p_def_idx is None:
    print("Error: 'Definition of Terms' heading not found!")
    exit(1)

print(f"Significance section spans from P{p_sig_idx} to P{p_def_idx}")

# Delete old paragraphs between p_sig_idx and p_def_idx (in reverse order)
for idx in range(p_def_idx - 1, p_sig_idx, -1):
    p_elem = doc.paragraphs[idx]._p
    p_elem.getparent().remove(p_elem)

# Now, insert the expanded, comprehensive Target Market Validation & UN SDG content
# We will insert new paragraphs right after p_sig_idx (Significance of the Study heading)
new_paragraphs = [
    "The engineering design, deployment, and evaluation of FlowJeep provide direct operational, economic, and societal value by addressing verified target market pain points across multiple public transit stakeholder tiers along the Malinta–Novaliches corridor. By bridging the critical visibility gap between paratransit operators and daily commuters through low-cost, edge-deployed IoT telemetry and predictive machine learning, this research substantiates target validation across the following primary, secondary, and institutional beneficiaries:",
    
    "1. To Traditional Public Utility Jeepney (PUJ) Drivers: Jeepney drivers operate under the socio-economic pressures of the traditional boundary system, wherein they must remit a fixed lease fee of ₱800.00 to ₱1,200.00 daily to vehicle owners before generating any personal take-home income. Under this arrangement, drivers shoulder one hundred percent of fluctuating diesel fuel expenses, making cruising behavior ('patok'—aimlessly driving along MacArthur Highway and Paso de Blas in search of fares) an economically destructive practice that consumes 2.5 to 3.0 liters of excess diesel daily (₱162.50 to ₱195.00/day). Furthermore, drivers rely on informal terminal barkers who extract ₱5.00 to ₱10.00 per dispatch without guaranteeing passenger volumes down the line. FlowJeep directly empowers drivers by replacing blind cruising with an intuitive, driver-facing demand heatmap that visualizes real-time commuter clusters waiting along intermediate route segments. This optimizes passenger turnover, curtails wasteful fuel expenditure, eliminates reliance on informal barkers, and delivers an estimated net monthly increase of over ₱6,700.00 in take-home earnings per driver.",

    "2. To Daily Public Transit Commuters: An estimated 45,000 daily commuters—predominantly factory workers in Valenzuela's industrial enclaves, service employees, and university students—navigate the 9.2-kilometer General Luis arterial corridor between Valenzuela and Novaliches Bayan. Commuters currently endure chronic, unpredictable curb-side waiting times averaging 30 to 60 minutes during morning and evening rush hours, frequently forced to wait at poorly lit, unshaded roadside stops exposed to extreme weather. Due to zero advance information regarding seat availability, commuters are repeatedly bypassed by overloaded vehicles or forced to board dangerously packed jeepneys, hanging from the rear handrails ('sabit'). FlowJeep provides commuters with a free, lightweight, and accessible mobile web application that displays real-time GPS vehicle positions, accurate arrival countdowns, and a clear three-tier occupancy metric (Available, Standing, Full). By enabling commuters to time their arrival at boarding points and broadcast anonymous 'I'm Waiting' pickup signals, FlowJeep substantially cuts roadside waiting stress, improves physical safety, and enhances daily transit dignity.",

    "3. To the MAVANODA Transport Service Cooperative Management: The Malinta-Valenzuela-Novaliches Drivers and Operators Transport Service Cooperative (MAVANODA), as the primary institutional partner, manages a fleet of over 50 franchised traditional jeepney units. Fleet managers currently possess zero real-time operational visibility, relying on fragmented phone calls and static clipboard logs at terminal ends. Commercial fleet management and telematics packages cost upwards of ₱15,000.00 to ₱30,000.00 per vehicle plus substantial monthly SaaS subscriptions, which are financially out of reach for traditional transport cooperatives. FlowJeep validates this market need by delivering an ultra-low-cost, cooperative-owned IoT hardware suite (allocated at ₱3,056.64 per vehicle when tapped into the 12V battery). The cooperative gains an operational administrative portal featuring automated passenger tally audits, headway variance alerts, and historical demand clustering, enabling balanced vehicle dispatching, reduced route bunching, and enhanced institutional competitiveness under the national public utility vehicle modernization agenda.",

    "4. To Local Government Units (LGUs) and Transport Regulators: The Valenzuela City Traffic Management Division (VCTMD), the Quezon City Department of Public Order and Safety (DPOS), the Metropolitan Manila Development Authority (MMDA), and the Land Transportation Franchising and Regulatory Board (LTFRB) face severe data scarcity regarding paratransit mobility patterns. Traditional jeepneys operate as informal, un-metered feeder systems lacking digitized trip records. FlowJeep supplies continuous, anonymized spatial-temporal telemetry documenting passenger load distribution, bottleneck chokepoints (such as the Paso de Blas NLEX interchange and Bagbag narrows), and empirical travel velocities across diverse weather conditions. Urban planners and traffic engineers can leverage these data-driven profiles to optimize traffic signal timings, designate rationalized jeepney loading/unloading bays, and establish empirical route capacity baselines for public transport rationalization.",

    "5. To Academic Researchers and Future Engineers: This investigation contributes an open-access, fully documented engineering reference for low-cost intelligent transportation systems (ITS) in developing urban contexts. It bridges theory and practice by providing validated hardware schematics, transient electrical suppression sub-circuits, dual-stage sensor fusion state machines (active infrared and edge vision), and random forest passenger load prediction algorithms calibrated specifically for tropical, high-vibration paratransit platforms. Future engineering cohorts can expand upon the published open architecture to integrate automated cashless fare collection, driver safety telemetry, or multi-route cooperative networks without having to re-engineer core tracking and counting modules.",

    "Alignment with United Nations Sustainable Development Goals (UN SDGs)",
    "Beyond localized operational benefits, FlowJeep is architected in direct alignment with the 2030 Agenda for Sustainable Development, actively contributing to four United Nations Sustainable Development Goals (SDGs):",

    "• SDG 9: Industry, Innovation, and Infrastructure (Target 9.1): FlowJeep fosters inclusive technological innovation by demonstrating that high-precision public transit tracking, automated passenger counting, and predictive demand analytics can be accomplished using low-cost, off-the-shelf microcontrollers and open-source software, making intelligent transport infrastructure accessible to economically constrained paratransit systems in emerging nations.",

    "• SDG 11: Sustainable Cities and Communities (Target 11.2): By providing real-time spatial tracking, arrival transparency, and crowdsourced demand signaling, FlowJeep significantly expands access to safe, affordable, accessible, and sustainable transport systems for daily commuters, with particular benefit to transit-dependent shift workers, women, and students along the heavily congested northern Metro Manila transit corridor.",

    "• SDG 12: Responsible Consumption and Production (Target 12.2): Traditional jeepney cruising ('patok') represents severe resource waste and inefficient fuel consumption. By providing demand visibility that eliminates aimless cruising and curbs excessive terminal idling, FlowJeep reduces diesel fuel consumption by an estimated 70 liters per vehicle monthly, directly promoting the sustainable and efficient use of natural energy resources.",

    "• SDG 13: Climate Action (Target 13.2): Optimizing paratransit routing and slashing unnecessary vehicle idling directly lowers urban greenhouse gas (GHG) emissions and airborne diesel particulate matter along the MacArthur Highway and General Luis Street corridors, actively mitigating localized air pollution and contributing to urban climate resilience."
]

# Insert after p_sig_idx
curr_p = doc.paragraphs[p_sig_idx]
for text in new_paragraphs:
    new_p = doc.add_paragraph()
    # Move new_p right after curr_p in XML
    curr_p._p.addnext(new_p._p)
    new_p.text = text
    new_p.paragraph_format.line_spacing = 1.5
    new_p.paragraph_format.space_after = Pt(6)
    
    # Check if heading
    is_heading = text == "Alignment with United Nations Sustainable Development Goals (UN SDGs)"
    for run in new_p.runs:
        run.font.name = "Times New Roman"
        if is_heading:
            run.font.size = Pt(12)
            run.font.bold = True
        else:
            run.font.size = Pt(12)
            if text.startswith(("1.", "2.", "3.", "4.", "5.", "•")):
                # Make the prefix bold
                pass
    curr_p = new_p

doc.save(DOCX_PATH)
print(f"Successfully updated Chapter 1 Significance and Limitations in: {DOCX_PATH}")
