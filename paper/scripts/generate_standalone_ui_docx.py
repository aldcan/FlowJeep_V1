# -*- coding: utf-8 -*-
"""
Generate a dedicated, standalone Word document containing ONLY the UI/UX Interface Design
with the 12 FlowJeep system screenshots in the requested alternating layout:
  photo  -------------- description
  description ------------ photo
  photo --------------- description
  ...

Output files:
- FlowJeep_UI_UX_Interface_Design.docx (root)
- paper/manuscripts/FlowJeep_UI_UX_Interface_Design.docx (mirrored)
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import shutil, os

def remove_table_borders(table):
    """Sets borders to none for clean, invisible layout grid."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def set_cell_margins(cell, top=100, bottom=100, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    cantSplit = parse_xml(f'<w:cantSplit {nsdecls("w")}/>')
    trPr.append(cantSplit)

def add_header_footer(doc):
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.5)
        s.right_margin = Inches(1.0)
        
        # Header
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("FlowJeep System — User Interface & Operational Prototype Specification")
        hrun.font.name = 'Times New Roman'
        hrun.font.size = Pt(8.5)
        hrun.font.italic = True
        hrun.font.color.rgb = RGBColor(120, 120, 120)
        
        # Footer
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Department of Computer Engineering • Polytechnic University of the Philippines")
        frun.font.name = 'Times New Roman'
        frun.font.size = Pt(8.5)
        frun.font.italic = True
        frun.font.color.rgb = RGBColor(120, 120, 120)

def main():
    doc = docx.Document()
    add_header_footer(doc)
    
    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("FLOWJEEP: USER INTERFACE (UI/UX) DESIGN AND SYSTEM PROTOTYPE SPECIFICATION")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(14)
    r_title.font.bold = True
    
    # Subtitle / Document Context
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(18)
    r_sub = p_sub.add_run("Comprehensive Operational Interface Screens Across Commuter, Driver, and Cooperative Fleet Workflows")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(80, 80, 80)
    
    # Section Heading
    p_sec = doc.add_paragraph()
    p_sec.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sec.paragraph_format.space_before = Pt(10)
    p_sec.paragraph_format.space_after = Pt(6)
    r_sec = p_sec.add_run("1. Graphical User Interface (GUI) Architecture and End-to-End User Experience")
    r_sec.font.name = 'Times New Roman'
    r_sec.font.size = Pt(12)
    r_sec.font.bold = True

    # Introductory Narrative
    p_intro = doc.add_paragraph()
    p_intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_intro.paragraph_format.line_spacing = 1.5
    p_intro.paragraph_format.space_before = Pt(0)
    p_intro.paragraph_format.space_after = Pt(16)
    intro_text = (
        "Complementing the physical hardware instrumentation installed on-board modern jeepneys, the digital software prototype "
        "comprises twelve specialized graphical user interface (GUI) screens spanning the complete paratransit operational workflow. "
        "Built within the React 19 and Tailwind CSS ecosystem and packaged via Capacitor for unified cross-platform Android and iOS execution, "
        "the user interfaces operationalize human-centered design principles tailored to Philippine public transit conditions: "
        "high-contrast typography, large touch targets (>48×48 dp) for one-handed commuter interaction while walking along busy streets, "
        "glanceable numerical telemetry for drivers under high-glare daytime road conditions, and comprehensive administrative fleet "
        "surveillance for transport service cooperative (MAVANODA) dispatchers. The twelve operational interface screens are presented "
        "below in an alternating two-column layout (Photo–Description / Description–Photo), documenting the end-to-end user journey across "
        "commuter discovery, active transit monitoring, roadside signaling, predictive crowding analytics, dispatcher surveillance, "
        "hardware synchronization, and driver governance."
    )
    r_intro = p_intro.add_run(intro_text)
    r_intro.font.name = 'Times New Roman'
    r_intro.font.size = Pt(11)

    # 12 Screens Data
    screen_data = [
        {
            "img": "cc7de9d5-1c44-4388-b19b-254e88aaa2a9.jfif",
            "fig_num": "Figure 1",
            "manuscript_ref": "Manuscript Figure 10",
            "title": "Commuter Corridor Discovery and Approaching Jeepney Tracking Interface",
            "desc": (
                "The primary discovery interface provides commuters with real-time situational awareness along the franchise corridor. "
                "A multi-modal search bar allows users to query specific destination landmarks or roadside streets along the "
                "Malinta–Novaliches route. The central interactive map canvas, rendered via Leaflet and OpenStreetMap tiles, displays "
                "approaching modern jeepneys (such as unit NDL-8421) dynamically tracked via GPS telemetry. The lower sliding card "
                "indicates critical operational telemetry: current vehicle transit status ('1 EN ROUTE'), estimated arrival time "
                "(~24 min, 8.8 km away), and real-time seating availability ('17 / 22 seats, 5 left'). A prominent crimson call-to-action "
                "bar provides one-tap access to the 'I Am Waiting' pickup signaling system, allowing prospective passengers to alert the "
                "approaching driver before the vehicle reaches their boarding zone."
            )
        },
        {
            "img": "0cda42c9-53fe-4a4a-afd4-a060e4515767.jfif",
            "fig_num": "Figure 2",
            "manuscript_ref": "Manuscript Figure 11",
            "title": "Commuter Active In-Transit Trip Monitoring Dashboard",
            "desc": (
                "Upon boarding an instrumented jeepney, the application transitions to the active trip monitoring dashboard. The header "
                "banner identifies the assigned vehicle (JEEP-NCR-0482 / plate NDL-8421) and the active route direction (Valenzuela "
                "Malinta to Novaliches Plaza, Northbound). A segmented progress bar illustrates trip progress (2.4 km / 9.4 km, 26% "
                "completed) with real-time timestamps for traversed stops (Paso de Blas at 6:48 AM) and the current active stop "
                "(Bagbaguin at 6:55 AM). Below the progress gauge, two paired telemetry cards present real-time cabin metrics: a live "
                "passenger tally (16 / 22 aboard, with 6 seats available) synchronized from the physical on-board unit via Firebase WebSocket, "
                "and a dynamic ETA countdown (6 minutes to Bagbaguin / Gen. Luis, 2.1 km ahead). This interface keeps on-board commuters "
                "informed of upcoming drop-off points."
            )
        },
        {
            "img": "2cf482de-96e0-4efd-88f6-f3ad905bd9a3.jfif",
            "fig_num": "Figure 3",
            "manuscript_ref": "Manuscript Figure 12",
            "title": "Corridor Itinerary and Sequential Stop-by-Stop Timeline",
            "desc": (
                "Expanding the itinerary drawer exposes the complete stop-by-stop schedule across the entire 9.2-kilometer operational "
                "corridor. Each authorized roadside boarding point is organized in sequential order: (1) Valenzuela Malinta Terminal "
                "(departed 6:41 AM), (2) Paso de Blas / NLEX interchange (passed 6:48 AM), (3) Bagbaguin / Gen. Luis (active stop, 6:55 AM, "
                "5 minutes away), (4) Kaybiga / Nova Junction (estimated 7:02 AM), and (5) Novaliches Bayan Plaza (terminal arrival estimated "
                "7:10 AM). Green check indicators denote completed transit segments, while the highlighted active card visualizes the "
                "vehicle's immediate destination. This transparent timeline eliminates arrival uncertainty for daily commuters, enabling "
                "precise scheduling for connecting transit transfers."
            )
        },
        {
            "img": "7e6fe1a5-9e2e-4b87-b923-479faf758c4d.jfif",
            "fig_num": "Figure 4",
            "manuscript_ref": "Manuscript Figure 13",
            "title": "Street-Level Route Polyline Map with Geospatial Snapping",
            "desc": (
                "The street-level map interface showcases FlowJeep's client-side map-matching engine in action. Utilizing an RBush 2D R-Tree "
                "spatial indexing structure, raw GPS coordinate fixes streamed from the u-blox NEO-6M receiver are projected orthogonally "
                "onto the nearest line segment of the authorized franchise route polyline along Paso de Blas. This eliminates erratic GPS "
                "multipath drift and prevents vehicle markers from visually jumping into adjacent building footprints or non-traversable "
                "residential alleys. The custom modern jeepney icon features an active 'NDL-8421 YOU' status chip. The bottom slide-up drawer "
                "provides real-time visibility into waiting passengers registered along the vehicle's immediate trajectory, allowing "
                "passengers and researchers to observe live demand aggregation along the corridor."
            )
        },
        {
            "img": "0a2cd8bc-dbdd-47e6-98f9-e469c864cce1.jfif",
            "fig_num": "Figure 5",
            "manuscript_ref": "Manuscript Figure 14",
            "title": "'I Am Waiting' Roadside Commuter Pickup Broadcast Screen",
            "desc": (
                "The 'I Am Waiting' interface closes the signaling gap identified in Chapter 2, empowering commuters waiting along General "
                "Luis Street to proactively signal approaching vehicles. The screen automatically detects the commuter's current GPS location "
                "and sets their desired corridor destination. Telemetry for approaching vehicles is rendered in real time, displaying the unit "
                "plate (NDL-8421), vehicle type (Modern Jeepney), estimated arrival time (24 min, 8.8 km away), and real-time passenger occupancy "
                "(16/22 aboard, 6 seats remaining). Tapping the high-contrast 'Signal Driver' button creates an anonymous, lightweight geographic "
                "pickup record in Firebase Realtime Database, which instantly alerts the driver's in-cabin navigation map to expect a passenger "
                "at that specific roadside location."
            )
        },
        {
            "img": "f231bfb0-9d04-4592-917a-53da79073b95.jfif",
            "fig_num": "Figure 6",
            "manuscript_ref": "Manuscript Figure 15",
            "title": "Passenger Demand Prediction and Meteorological Status Interface",
            "desc": (
                "The predictive analytics interface displays passenger demand forecasts generated by the backend Random Forest regression model. "
                "Users can select monitored transit zones along the corridor, such as Bagong Pagasa or Paso de Blas. A weekly calendar selector "
                "allows commuters to inspect historical and upcoming travel days. Grounded in the findings of Rashvand et al. (2025), live weather "
                "variables are integrated as non-optional inference features via the OpenWeatherMap API: the panel displays the current observed "
                "temperature (29°C), sky condition ('Overcast Clouds'), and daily temperature bounds (31°C high / 26°C low). By incorporating "
                "live precipitation and temperature data, the model accurately anticipates weather-induced demand surges along the paratransit corridor."
            )
        },
        {
            "img": "bbc4e0f7-a319-4c22-8664-d6b4cc834f1b.jfif",
            "fig_num": "Figure 7",
            "manuscript_ref": "Manuscript Figure 16",
            "title": "Seven-Day Corridor Passenger Occupancy Trend Analytics",
            "desc": (
                "The lower segment of the forecast interface presents a 7-day corridor passenger occupancy trend chart. Daily bars categorized "
                "by day of the week illustrate projected crowding levels categorized into three operational thresholds: crimson for severe "
                "overcrowding (90%+ Surge), amber for moderate load (80–89% Busy), and green for comfortable seating (<80% Open). This longitudinal "
                "trend analysis enables commuters to plan departure times during off-peak windows and assists transport cooperatives in projecting "
                "vehicle dispatch schedules across weekdays versus weekends."
            )
        },
        {
            "img": "53314ec1-9f9f-4e62-ac93-1d1d7384e614.jfif",
            "fig_num": "Figure 8",
            "manuscript_ref": "Manuscript Figure 17",
            "title": "Transport Cooperative (MAVANODA) Fleet Dispatcher Console",
            "desc": (
                "Designed for transport cooperative dispatchers and fleet administrators, the operator console provides macro-level fleet "
                "surveillance across the franchise corridor. The crimson operational summary banner visualizes real-time fleet deployment "
                "metrics: active units on the road (1), inactive units (0), and total registered fleet size (1). Individual vehicle cards "
                "summarize live telemetry: unit plate NDL-8421 (JEEP-NCR-0482, Modern Isuzu QKR Euro-4), operational status ('LIVE ON ROAD'), "
                "active route, assigned driver (Ranzel Cerezo), instantaneous passenger occupancy (18 / 22 pax), and live travel speed (22 km/h). "
                "Dispatchers can tap 'Track' to access full-screen live vehicle telemetry."
            )
        },
        {
            "img": "b79553b2-3f86-419a-b65c-6d893fade6e7.jfif",
            "fig_num": "Figure 9",
            "manuscript_ref": "Manuscript Figure 18",
            "title": "Operator Real-Time Corridor Tracking Radar",
            "desc": (
                "The operator live radar interface renders the vehicle's spatial position along the street grid of Novaliches and Valenzuela. "
                "Vehicle NDL-8421 is tracked with a direction-oriented bus icon with simulated live telemetry. The bottom monitoring drawer exposes "
                "critical operational telemetry: route designation (Novaliches – Valenzuela via Gen. Luis), live passenger count (17/22 aboard), "
                "instantaneous vehicle velocity (23 km/h), driver identity (Ranzel Cerezo), and active waiting commuter count ('1 waiting passenger "
                "on route'). This centralized view allows dispatchers to monitor speed compliance and detect route headway bunching in real time."
            )
        },
        {
            "img": "eeb38d0d-e42b-4e31-8161-a761a7efdccf.jfif",
            "fig_num": "Figure 10",
            "manuscript_ref": "Manuscript Figure 19",
            "title": "Operator Regional Fleet Geographic Overview and Macro Transit Grid",
            "desc": (
                "The regional geographic overview provides a macro-perspective of the broader northern Metro Manila transit grid, spanning "
                "Quezon City, North Luzon Expressway (NLEX), and Valenzuela City. Telemetry feeds from Firebase Realtime Database update the "
                "vehicle pin with low latency, reporting vehicle speed (22 km/h), passenger occupancy (19/22 pax), and assigned driver information. "
                "The regional view allows cooperative managers and local government transport planners to observe inter-city connectivity, traffic "
                "choke points at expressway junctions, and overall corridor throughput."
            )
        },
        {
            "img": "a7ef0ea2-1756-4850-ab2f-91ce829508c0.jfif",
            "fig_num": "Figure 11",
            "manuscript_ref": "Manuscript Figure 20",
            "title": "Fleet Unit Profile and Hardware Telematics Synchronization Portal",
            "desc": (
                "The fleet unit management interface establishes the linkage between physical on-board IoT hardware and digital fleet assets. "
                "Each vehicle record (such as unit NDL-8421, a 22-seat Modern Isuzu QKR Euro-4) is explicitly paired with its physical hardware "
                "device identifier ('DEV-ESP32-01') and cellular telemetry module ('AIR780E'). The interface displays hardware connectivity "
                "status, assigned driver details (Mang Rodolfo Santos), and authorized route assignments. This administrative coupling ensures "
                "that telemetry packets arriving via MQTT and Firebase are accurately attributed to the correct physical vehicle and cooperative "
                "franchise record."
            )
        },
        {
            "img": "38921438-f3d2-4c64-9bce-55a44a146bb8.jfif",
            "fig_num": "Figure 12",
            "manuscript_ref": "Manuscript Figure 21",
            "title": "Driver Roster and Role-Based Account Management Console",
            "desc": (
                "The driver account management portal enables cooperative administrators to maintain an authenticated roster of authorized "
                "paratransit operators. Each driver profile (such as Mang Rodolfo Santos and Ranzel Cerezo) includes verified contact details, "
                "professional driver's license credentials (e.g., N03-14-884210), and operational status. Drivers are linked to specific fleet "
                "units and edge hardware devices with real-time synchronization flags ('Linked & Synced'). This role-based access control "
                "guarantees system security, ensures accountability under the cooperative governance model, and supports fair driver "
                "compensation based on logged trip metrics."
            )
        }
    ]

    img_folder = 'FlowJeep_Interface_Screenshots'

    # Build alternating tables
    for idx, item in enumerate(screen_data):
        img_path = os.path.abspath(os.path.join(img_folder, item['img']))
        fig_cap = f"{item['fig_num']}. {item['title']}"
        desc_text = item['desc']
        
        # Create a 1-row, 2-col borderless table
        tbl = doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl)
        
        row = tbl.rows[0]
        prevent_row_split(row)
        
        # Alternating columns:
        # Even: Photo Left (Col 0), Desc Right (Col 1)
        # Odd:  Desc Left (Col 0),  Photo Right (Col 1)
        is_photo_left = (idx % 2 == 0)
        
        if is_photo_left:
            col_photo = row.cells[0]
            col_desc = row.cells[1]
            col_photo.width = Inches(2.50)
            col_desc.width = Inches(3.40)
        else:
            col_desc = row.cells[0]
            col_photo = row.cells[1]
            col_desc.width = Inches(3.40)
            col_photo.width = Inches(2.50)
            
        col_photo.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        col_desc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_margins(col_photo, top=100, bottom=100, left=80, right=80)
        set_cell_margins(col_desc, top=100, bottom=100, left=100, right=100)
        
        # Populate Photo Cell
        p_img = col_photo.paragraphs[0]
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(4)
        r_img = p_img.add_run()
        r_img.add_picture(img_path, width=Inches(2.35))
        
        # Caption below photo
        p_cap = col_photo.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.line_spacing = 1.15
        p_cap.paragraph_format.space_before = Pt(4)
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run(fig_cap)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(9.5)
        r_cap.font.bold = True
        
        # Populate Description Cell
        p_desc = col_desc.paragraphs[0]
        p_desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_desc.paragraph_format.line_spacing = 1.3
        p_desc.paragraph_format.space_before = Pt(4)
        p_desc.paragraph_format.space_after = Pt(6)
        r_desc = p_desc.add_run(desc_text)
        r_desc.font.name = 'Times New Roman'
        r_desc.font.size = Pt(10.5)

        # Subtle spacing paragraph after table
        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(0)
        p_spacer.paragraph_format.space_after = Pt(10)
        
        print(f"Added Screen {idx+1} ({'Photo-Desc' if is_photo_left else 'Desc-Photo'}): {item['fig_num']}")

    out_file = 'FlowJeep_UI_UX_Interface_Design.docx'
    doc.save(out_file)
    print(f"Successfully generated standalone UI/UX docx: {out_file}")
    
    # Mirror in paper/manuscripts
    os.makedirs(os.path.join('paper', 'manuscripts'), exist_ok=True)
    mirror_file = os.path.join('paper', 'manuscripts', out_file)
    shutil.copy2(out_file, mirror_file)
    print(f"Synchronized copy to: {mirror_file}")

if __name__ == '__main__':
    main()
