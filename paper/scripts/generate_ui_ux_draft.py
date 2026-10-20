# -*- coding: utf-8 -*-
"""
Generate a standalone DRAFT file incorporating the UI/UX Interface Design section
and composite screenshots into Chapter 3 without modifying the main manuscript:
Output: 'Final Manuscript - 3101_DRAFT_UI_UX.docx'
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import shutil, os

def run():
    src_path = 'Final Manuscript - 3101.docx'
    draft_path = 'Final Manuscript - 3101_DRAFT_UI_UX.docx'
    
    # Copy src to draft
    shutil.copy2(src_path, draft_path)
    print(f"Created draft copy: {draft_path}")
    
    doc = docx.Document(draft_path)
    
    # Locate Figure 9 (Left Side View of Prototype) or References heading
    ref_idx = -1
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().lower() == 'references' and i > 400:
            ref_idx = i
            break
            
    print(f"References begins at paragraph {ref_idx}")
    ref_p = doc.paragraphs[ref_idx]
    
    # Helper to insert paragraph before references
    def add_section_paragraph(text, style='Normal', bold_prefix=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6):
        new_p = doc.add_paragraph(style=style)
        ref_p._p.addprevious(new_p._p)
        new_p.alignment = align
        new_p.paragraph_format.line_spacing = 2.0
        new_p.paragraph_format.space_before = Pt(space_before)
        new_p.paragraph_format.space_after = Pt(space_after)
        
        if bold_prefix:
            r_bold = new_p.add_run(bold_prefix)
            r_bold.font.bold = True
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(12)
            
        r_text = new_p.add_run(text)
        r_text.font.name = 'Times New Roman'
        r_text.font.size = Pt(12)
        return new_p

    def add_heading_paragraph(text, space_before=18, space_after=6):
        new_p = doc.add_paragraph()
        ref_p._p.addprevious(new_p._p)
        new_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        new_p.paragraph_format.line_spacing = 2.0
        new_p.paragraph_format.space_before = Pt(space_before)
        new_p.paragraph_format.space_after = Pt(space_after)
        r = new_p.add_run(text)
        r.font.bold = True
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return new_p

    def add_image_figure(img_path, caption_text, width_in=5.8):
        # Image paragraph
        p_img = doc.add_paragraph()
        ref_p._p.addprevious(p_img._p)
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(12)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_in))
        
        # Caption paragraph
        p_cap = doc.add_paragraph()
        ref_p._p.addprevious(p_cap._p)
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.line_spacing = 1.15
        p_cap.paragraph_format.space_before = Pt(4)
        p_cap.paragraph_format.space_after = Pt(14)
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.bold = True

    # ----------------------------------------------------
    # Insert Section: User Interface (UI/UX) Design & Client Applications
    # ----------------------------------------------------
    add_heading_paragraph("User Interface (UI/UX) Design and System Prototype Screens")
    
    p1 = (
        "Complementing the physical hardware enclosure detailed in the preceding 3D models, the digital software prototype "
        "comprises three specialized, role-based graphical user interfaces (GUIs) tailored to the distinct operational needs "
        "of commuters, drivers, and transport cooperative dispatchers. Built within the React 19 and Tailwind CSS framework "
        "and packaged via Capacitor for cross-platform Android and iOS mobile execution, the user interfaces embody "
        "human-centered design principles optimized for paratransit operational realities: high-contrast typography, "
        "glanceable status telemetry, large touch targets (>48×48 dp) for one-handed operation, and low cognitive "
        "distraction under direct sunlight and high-vibration transit conditions."
    )
    add_section_paragraph(p1)

    # 1. Commuter Mobile Interface
    p2 = (
        "1. Commuter Mobile Application Interface: The commuter-facing interface serves as a real-time transit decision-support "
        "tool, eliminating the bilateral information asymmetry documented in Chapter 2. As illustrated in Figure 10, the application "
        "displays the official Malinta–Novaliches corridor polyline on an interactive Leaflet map canvas. When the u-blox NEO-6M "
        "module streams vehicle coordinates, the client-side RBush 2D R-Tree index snaps the jeepney marker orthogonally onto "
        "the route in sub-millisecond execution time, ensuring smooth visual tracking without building jumping (Figure 10a). "
        "Dynamic color-coded occupancy badges (Green: Available, Amber: Standing/Crowded, Red: Full) provide immediate load "
        "awareness. Commuters can tap the high-contrast 'I'm Waiting' button (Figure 10b), which broadcasts an anonymous GPS pickup "
        "request pin to Firebase Realtime Database. Furthermore, commuters can access an hourly passenger load forecast modal "
        "(Figure 10c) driven by the server-side Random Forest model, visualizing predicted passenger congestion across morning, "
        "afternoon, and evening travel periods alongside live OpenWeatherMap meteorological indicators."
    )
    add_section_paragraph(p2)
    
    img_commuter = r'scratch\ui_composite_figures\fig_commuter_interface.png'
    cap_commuter = (
        "Figure 10: FlowJeep Commuter Mobile Application Interface: (a) Real-Time Vehicle Tracking with Route-Constrained Snapping; "
        "(b) \"I'm Waiting\" Roadside Pickup Request Broadcast; (c) Random Forest 24-Hour Passenger Load and Weather Forecast Modal."
    )
    add_image_figure(img_commuter, cap_commuter, width_in=5.8)

    # 2. Driver In-Cabin Cockpit Interface
    p3 = (
        "2. Driver In-Cabin Cockpit and Navigation Interface: The driver-facing interface is engineered strictly for minimal cognitive "
        "load and high glanceability, allowing paratransit drivers to monitor passenger capacity and roadside demand without taking their "
        "attention off congested urban roadways. Displayed on a dashboard-mounted mobile terminal, the cockpit view (Figure 11a) "
        "features an oversized circular capacity gauge indicating live seat occupancy (e.g., '14 / 16 Passengers - 88% Full'), "
        "supplemented by rapid single-tap manual increment/decrement override buttons for driver verification. When in transit, "
        "the corridor navigation screen (Figure 11b) renders the live jeepney location alongside pulsing roadside alert pins "
        "representing waiting commuters who activated the 'I'm Waiting' feature. This forward-looking demand signaling enables "
        "drivers to anticipate boarding clusters along General Luis Street and eliminate redundant curbside idling, operationalizing "
        "the fuel conservation benefits proven in Table 11."
    )
    add_section_paragraph(p3)

    img_driver = r'scratch\ui_composite_figures\fig_driver_interface.png'
    cap_driver = (
        "Figure 11: FlowJeep Driver In-Cabin Navigation Interface: (a) Glanceable Cockpit Dashboard with Live Capacity Gauge; "
        "(b) Corridor Navigation Map with Approaching Roadside Commuter Demand Pins."
    )
    add_image_figure(img_driver, cap_driver, width_in=4.4)

    # 3. Cooperative Fleet Operator Dashboard
    p4 = (
        "3. Transport Cooperative Fleet Operator Dashboard: Designed for desktop dispatch consoles and tablet monitoring stations "
        "at MAVANODA headquarters, the operator dashboard provides administrative visibility over fleet distribution, passenger throughput, "
        "and route compliance. The fleet overview console (Figure 12a) summarizes active vehicle counts, route completion percentages, "
        "and telemetry health indicators (4G signal strength and GPS satellite lock). The live fleet tracking radar (Figure 12b) renders "
        "simultaneous positions for all instrumented jeepneys along the corridor, alerting dispatchers to headway bunching or route deviations. "
        "Finally, the spatial passenger demand heatmap (Figure 12c) aggregates historical and real-time commuter waiting coordinates, "
        "empirically highlighting persistent transit demand bottlenecks (such as Paso de Blas and Malinta Terminal) to guide strategic "
        "cooperative fleet scheduling and dispatch intervals."
    )
    add_section_paragraph(p4)

    img_operator = r'scratch\ui_composite_figures\fig_operator_interface.png'
    cap_operator = (
        "Figure 12: FlowJeep Cooperative Fleet Operator Web Dashboard: (a) Fleet Operations and Telemetry Status Overview; "
        "(b) Corridor Live Fleet Tracking Radar; (c) Aggregated Spatial Commuter Demand and Boarding Heatmap."
    )
    add_image_figure(img_operator, cap_operator, width_in=5.8)

    # Save draft file
    doc.save(draft_path)
    print(f"Draft file successfully saved to: {draft_path}")
    
    # Also save copy in paper/manuscripts/
    paper_draft = os.path.join('paper', 'manuscripts', 'Final Manuscript - 3101_DRAFT_UI_UX.docx')
    shutil.copy2(draft_path, paper_draft)
    print(f"Copied draft to: {paper_draft}")

if __name__ == '__main__':
    run()
