# Script to write and compile updated Chapter 1 Revised with all 5 refinements
import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

chapter_1_text = """# CHAPTER 1

## THE PROBLEM AND ITS SETTING

### Introduction

Mechanics converted surplus military jeeps into paratransit vehicles after World War II. Today, traditional jeepneys carry millions of passengers across hundreds of routes in Metro Manila (Dimalanta et al., 2023). The Land Transportation Franchising and Regulatory Board reports that jeepney trips supply forty percent of public transit volume in the capital region (LTFRB, 2023). Yet operators run these fleets without digital tracking tools, fixed timetables, or passenger information screens. Commuters absorb the resulting delays on crowded street corners every day.

The scale of urban demand strains this informal network. Regulators record nine million passenger boardings on Metro Manila jeepneys each weekday (Romero, 2024). Traditional units carry sixteen to twenty-two passengers per trip, serving dense neighborhoods that lack train lines and formal bus routes. Between 2019 and 2024, the capital fleet shrank because of pandemic closures and vehicle retirements under the national modernization program. The transport sector lost twenty-four percent of its active utility vehicles during this five-year window (Wyman, 2024). Private car traffic grew thirty percent over the same period, gridlocking major corridors and slowing jeepney turnaround times. The 2024 Urban Mobility Readiness Index ranked Metro Manila sixty-third among seventy international cities (Wyman, 2024). You wait on the curb in Valenzuela or Novaliches without knowing when the next jeepney will appear, or whether you can secure a seat inside.

Route cuts deepened these roadside delays. The IBON Foundation recorded that transport cooperatives resumed service on 651 of 900 regional routes following pandemic lockdowns. The active traditional fleet fell from 74,000 to 49,959 units, a thirty-three percent loss of rolling stock (Wyman, 2024). Small owner-drivers face high maintenance costs and rising pump prices without credit lines or government subsidies (Dimalanta et al., 2023). Many drivers abandoned their franchises. Their departure thinned vehicle headways on high-volume roads, leaving riders without travel updates. Commuters lack access to dispatch counts, vehicle positions, or arrival windows.

Informal transit systems present unique engineering constraints. Paratransit vehicles do not use automated station turnstiles or fixed timetable software. Individual operators and small transport cooperatives control these fleets with limited capital reserves. Academic transport studies focus on municipal rail lines and scheduled city buses, overlooking paratransit corridors. Yet engineers can deploy low-power spatial hardware on flexible transit routes. Microcontroller GPS modules and mobile browser maps help commuters track vehicle arrivals (Nasir et al., 2025). Optical sensors at passenger doorways record boardings and alightings without manual ticket validation (Radovan et al., 2024; Jurak et al., 2023). Applying these low-cost tools to traditional jeepneys operating in dense tropical corridors resolves a major engineering challenge in paratransit research.

Previous Philippine studies tested isolated telemetry devices. Ragunton et al. (2024) developed the JeePS web locator, which generated broad travel estimates on select test paths. Gonzaga et al. (2023) built the PaRA alert unit to signal vehicle locations along a rural Bulacan road. Paltep et al. (2025) proposed the PAYSADA smartcard concept to collect fares on a provincial university campus. These prior projects confirmed that microcontrollers can transmit jeepney telemetry. However, earlier researchers omitted machine learning occupancy forecasts, interactive passenger demand markers, and road-snapped arrival estimates. FlowJeep unifies these three capabilities on active transit routes.

This investigation develops FlowJeep, an edge-vision tracking and passenger load prediction platform for urban paratransit. The research team deploys FlowJeep on two traditional jeepneys with the MAVANODA cooperative along the Malinta to Novaliches corridor. Hardware units combine an AI Thinker ESP32-CAM board, a u-blox NEO-6M satellite receiver, and dual E18-D80NK infrared doorway sensors. The on-board unit uploads coordinate streams and passenger counts to a cloud database over a LuatOS Air780E LTE Cat-1 cellular modem. Commuters access a web application on their mobile browsers to view vehicle coordinates, three-tier occupancy badges, road-snapped arrival estimates, and crowd wait markers. A Random Forest regression script generates short-term occupancy forecasts from time intervals, seasonal weather feeds, and historical trip logs.

### Theoretical Framework

Five theoretical foundations guide this study: the ISO/IEC 25010:2023 Product Quality Model, the Agile development lifecycle, machine learning regression theory, the Technology Acceptance Model (TAM), and spatial navigation theory.

The ISO/IEC 25010:2023 standard provides testing criteria for system evaluation. The research team measures five product characteristics: functional suitability, performance efficiency, usability, reliability, and security. Evaluators verify functional suitability by checking GPS accuracy, arrival predictions, and crowd demand updates against field baselines. Performance efficiency tests track cellular packet latency and database synchronization speeds. Usability metrics capture how commuters navigate the responsive browser interface on mobile touchscreens (ISO, 2023).

The Agile lifecycle directs the engineering process. Hardware-software co-design requires iterative testing because urban road friction, cellular dead zones, and vibration strain embedded components. A rigid waterfall plan prevents mid-course adjustments. Agile sprints allow the team to recalibrate sensor placement, optimize camera trigger thresholds, and refine database payloads after road trials. Commuter survey ratings from early field sprints shape the interface updates of subsequent development cycles (Pargaonkar, 2023).

Statistical learning theory anchors passenger load forecasting. Departure hour, calendar day, rainfall levels, and boarding counts determine vehicle occupancy as a continuous numeric value. The team trains a Random Forest regressor on route history and scores model accuracy against manual observer counts using Mean Absolute Error, Root Mean Square Error, and the coefficient of determination. Commuter demand mapping operates through direct message relays. When you tap the wait button in the web application, the client writes your coordinate to the database. The driver radar map and dispatcher screen render your location marker on the route polyline.

Spatial navigation theory governs vehicle positioning and arrival estimates. On-board units record satellite coordinates at fixed sampling intervals and publish data payloads to a cloud broker (Moumen et al., 2023). Dense roadside buildings cause signal bounce, which creates seven to thirteen meters of consumer receiver drift in urban canyons (Tomastik et al., 2022). The FlowJeep calculation engine projects raw user coordinates to feasible roadside stops along the corridor polyline using an R-Tree spatial index. The algorithm calculates travel duration to that snapped curb coordinate using live vehicle speed and historic segment profiles.

The Technology Acceptance Model (TAM) structures user evaluation. Davis defined two core beliefs that determine technology adoption: Perceived Usefulness (PU) and Perceived Ease of Use (PEOU). Perceived Usefulness measures whether you find live tracking, occupancy badges, and arrival estimates helpful for planning your commute along General Luis Street. Perceived Ease of Use measures whether you can operate the web interface without formal technical instruction. The team surveys corridor commuters with five-point Likert scales, testing whether user scores exceed the target acceptance threshold.

These five pillars form a layered engineering structure. Spatial theory governs location data acquisition. Embedded firmware and computer vision algorithms process passenger movements. The Random Forest model forecasts future route loads. The responsive web application delivers vehicle information to commuters and drivers. ISO/IEC 25010 and TAM provide objective benchmarks to verify system effectiveness and commuter adoption.

### Conceptual Framework

This research applies the Input-Process-Output (IPO) model to structure data transformations across on-board hardware, cloud servers, and browser clients on the Malinta to Novaliches route.

Figure 1. Input-Process-Output (IPO) Conceptual Framework

System inputs comprise sensor readings, mobile GPS signals, and external cloud interfaces. A u-blox NEO-6M satellite receiver mounted on the jeepney cab acquires latitude, longitude, vehicle speed, and compass heading. Two E18-D80NK infrared sensors positioned at the doorway detect passenger ingress and egress through sequential beam interrupts. An OV2640 camera captures QVGA doorway frames when passengers trip the optical beams. Waiting commuters submit pickup coordinates through the responsive web application. The web client also captures destination selections and snaps those coordinates to corridor road segments. The OpenWeatherMap interface supplies current ambient temperature and humidity. The Open-Meteo Historical Archive supplies multi-year rainfall baselines. OpenStreetMap servers supply road vector geometry, and local transport records provide historic route ridership logs.

System processes transform raw inputs into passenger metrics. The microcontroller parses satellite NMEA strings on hardware serial pins. The edge processor monitors beam-break interrupts to register entry or exit direction and triggers a camera frame capture. The Air780E cellular modem uploads telemetry packets and image bursts to the cloud broker over MQTT. A Python inference server receives doorway frames and executes YOLOv8n object detection to count persons inside the frame. The vision pipeline cross-checks infrared trip counts against detected passenger bodies, correcting for grouped boardings. The server writes validated passenger totals and vehicle coordinates to Firebase Realtime Database nodes. A Random Forest regression script generates occupancy forecasts from temporal features and weather indicators. The routing engine projects destination coordinates onto route polylines and computes arrival minutes using segment speeds. The web client renders moving jeepney markers, passenger volume gauges, driver radar screens, and dispatcher management views.

System outputs deliver actionable transit data to commuters, drivers, and transport cooperatives. The commuter web map displays live jeepney markers moving along General Luis Street. The occupancy meter shows a three-tier badge marking available seats below eighty percent, near-full loads between eighty and ninety-five percent, and full capacity above ninety-five percent. The arrival panel reports the estimated travel duration to your snapped roadside pickup point. The commuter demand layer plots waiting passenger markers along the corridor, guiding driver pickup decisions and cooperative dispatch schedules. Dispatchers view fleet status, driver assignments, and hardware health flags on an administrative web portal. Evaluation outputs document spatial error in meters, arrival deviation in seconds, passenger counting error, forecast regression fit, signal delivery latency, and user acceptance ratings.

A closed feedback loop refines machine learning performance over time. The system archives vision-validated passenger counts from operational runs into historical route logs. The research team feeds these accumulated trip records into the Random Forest model during scheduled maintenance cycles. ETA diagnostic logs remain separate for timing verification. Adding verified field records improves prediction accuracy as seasonal weather and passenger flows shift.

### Statement of the Problem

This study designs, builds, and evaluates FlowJeep, a paratransit tracking and passenger load prediction platform with interactive commuter demand mapping. The investigation answers five primary research questions:

1. How do current transit conditions affect commuters on the Malinta to Novaliches corridor regarding:  
   1.1 Roadside wait times and vehicle overcrowding?  
   1.2 Commuter access to real-time jeepney arrival information?

2. What is the operational development status of the FlowJeep prototype across:  
   2.1 On-board camera vision, infrared sensors, and GPS positioning hardware?  
   2.2 Responsive web client software and Random Forest machine learning models?  
   2.3 Cellular data communications and cloud database infrastructure?

3. What level of software acceptability does the system achieve under ISO/IEC 25010:2023 across:  
   3.1 Functional Suitability?  
   3.2 Usability?  
   3.3 Reliability?  
   3.4 Performance Efficiency?  
   3.5 Security?

4. How does the system perform regarding:  
   4.1 Vehicle position tracking and route polyline rendering?  
   4.2 Passenger boarding and alighting counts with three-tier occupancy indicators?  
   4.3 Random Forest passenger load predictions?  
   4.4 Dynamic arrival time calculations to snapped roadside stopping points?  
   4.5 Real-time display accuracy and signal latency of commuter demand markers?

5. What level of technology acceptance do corridor commuters report under the Technology Acceptance Model regarding:  
   5.1 Perceived Usefulness?  
   5.2 Perceived Ease of Use?

### Hypotheses

The research team tests six hypotheses to evaluate system performance and user adoption along the Malinta to Novaliches corridor, structured across six evaluation dimensions:

Hypothesis 1: System Quality Acceptability  
Null Hypothesis: The mean acceptability score of FlowJeep across the five ISO/IEC 25010:2023 quality characteristics falls below the minimum Good benchmark of 3.50.  
Alternative Hypothesis: The mean acceptability score of FlowJeep across the five ISO/IEC 25010:2023 quality characteristics reaches or exceeds the Good benchmark of 3.50.

Hypothesis 2: GPS Positional Error  
Null Hypothesis: The mean Haversine spatial error of vehicle GPS coordinates compared to field reference markers on the Malinta to Novaliches corridor equals or exceeds 13.0 meters.  
Alternative Hypothesis: The mean Haversine spatial error of vehicle GPS coordinates compared to field reference markers on the Malinta to Novaliches corridor falls below 13.0 meters.

Hypothesis 3: Arrival Time Calculation Error  
Null Hypothesis: The mean absolute error between computed arrival times and actual vehicle arrival seconds at designated corridor stops equals or exceeds 90.0 seconds.  
Alternative Hypothesis: The mean absolute error between computed arrival times and actual vehicle arrival seconds at designated corridor stops falls below 90.0 seconds.

Hypothesis 4: Passenger Counting Error and Load Prediction Performance  
Null Hypothesis: The mean absolute counting error of the fused infrared and vision pipeline equals or exceeds 2.0 passengers per trip segment, and the Random Forest model achieves a coefficient of determination below 0.50.  
Alternative Hypothesis: The mean absolute counting error of the fused infrared and vision pipeline falls below 2.0 passengers per trip segment, and the Random Forest model achieves a coefficient of determination equal to or exceeding 0.50.

Hypothesis 5: Commuter Technology Acceptance  
Null Hypothesis: Mean Perceived Usefulness and Perceived Ease of Use scores from corridor commuters fall below the Good benchmark of 3.50 on a five-point scale.  
Alternative Hypothesis: Mean Perceived Usefulness and Perceived Ease of Use scores from corridor commuters reach or exceed the Good benchmark of 3.50 on a five-point scale.

Hypothesis 6: Commuter Demand Marker Reliability and Latency  
Null Hypothesis: The display success rate of commuter waiting markers falls below ninety percent, or the signal delivery latency from mobile submission to driver radar display equals or exceeds 3.0 seconds during field trials.  
Alternative Hypothesis: The display success rate of commuter waiting markers reaches or exceeds ninety percent, and the signal delivery latency from mobile submission to driver radar display falls below 3.0 seconds during field trials.

### Scope and Limitations of the Study

This investigation designs, constructs, and tests FlowJeep along the Malinta to Novaliches transit corridor in Metro Manila. The engineering team equips two traditional jeepneys with prototype hardware alongside the MAVANODA transport cooperative. The system provides six functions: satellite vehicle tracking on digital maps, automated passenger counting using infrared sensors and camera vision, arrival estimates calculated to snapped roadside points, corridor route rendering, crowdsourced passenger demand mapping, and Random Forest occupancy forecasting. Primary beneficiaries include commuters who travel along General Luis Street. Secondary beneficiaries include MAVANODA dispatchers who schedule vehicle headways and transport regulators who plan paratransit routes. The research team conducts field trials and survey collections during the 2026 to 2027 academic year.

Several physical constraints limit the study scope. The research team collects evaluation metrics on the Malinta to Novaliches road segment, so findings reflect the specific road width, passenger stops, and traffic bottlenecks of this corridor. Two instrumented vehicles constrain initial training records to ten thousand trip segments, requiring synthetic pre-training to calibrate early model weights before local field data accumulates. Cellular signal drops in dense road pockets create transmission lag, delaying map updates. Commuter demand markers require passengers to open the web application and tap the wait button, leaving unmapped gaps where riders choose not to use mobile devices. Urban building walls cause satellite signal reflection that introduces spatial drift on consumer GPS receivers. Heavy passenger rushes where multiple riders push through the door frame together test the bounds of the optical vision pipeline, though camera verification reduces miscounts. Field schedules confine physical observations to designated dry and wet season trial days within the academic calendar.

### Significance of the Study

This research contributes operational tools and transit data to five beneficiary groups:

To Commuters: You view approaching vehicle locations, available seats, and arrival countdowns on your phone screen before walking to the road. You avoid boarding overloaded vehicles and plan departure times using live corridor data.

To Jeepney Operators and Cooperatives: MAVANODA dispatchers replace verbal driver guesses with real-time fleet radar maps and passenger volume counts. Cooperative managers use spatial demand clusters to assign vehicles during morning and evening rush hours.

To Transport Regulators: The Land Transportation Franchising and Regulatory Board and urban planning agencies gain empirical paratransit travel profiles. Regulators examine passenger queue clusters and trip durations to design route contracts under public utility vehicle modernization programs.

To Academic Researchers: This project provides hardware schematics, firmware state machines, and sensor fusion algorithms designed for traditional paratransit vehicles. Researchers gain open field benchmarks on edge vision accuracy, cellular IoT reliability, and paratransit demand mapping in tropical urban settings.

To Future Developers and Engineers: System documentation, cloud schemas, and web interfaces supply an open foundation for transit engineering. Future teams can add contactless fare modules or multi-route coordination tools without rebuilding core tracking architecture.

### Definition of Terms

Active Web Application: A responsive browser client built with React and TypeScript that displays live transit data on mobile and desktop viewports without requiring app store installations. FlowJeep commuters load this client to track approaching vehicles, view seat availability, and signal pickup locations.

Air780E Cellular Module: An LTE Cat-1 wireless transceiver that connects embedded microcontrollers to cellular networks. The FlowJeep vehicle unit uses this module to stream GPS coordinates and upload camera snapshots to cloud servers over standard cellular frequencies.

Circular Error Probable: A numeric measure of spatial precision describing the radius of a circle containing fifty percent of measured GPS positions. Evaluators calculate spatial error as the Haversine distance between reported coordinates and field markers along General Luis Street.

Dual Infrared Sensors: A pair of E18-D80NK optical sensors mounted across the vehicle doorway. The sensors emit infrared light beams to detect crossing passengers, determining boarding or alighting direction through sequential trigger timestamps.

ESP32-CAM: An embedded microcontroller board combining an Espressif dual-core processor, an OV2640 camera sensor, and hardware serial ports. The FlowJeep vehicle unit uses this board to read infrared beam states, capture doorway images, and manage serial modem communications.

Firebase Realtime Database: A cloud-hosted document database that synchronizes data payloads across connected web clients over persistent network connections. FlowJeep stores vehicle telemetry, doorway events, and commuter waiting pings in this repository.

General Luis Corridor: The eight-kilometer urban road connecting Malinta in Valenzuela City to Novaliches Bayan in Quezon City. MAVANODA drivers operate traditional jeepneys along this corridor to serve regional commuters.

Ground Truth Baseline: Field measurements recorded by human observers to evaluate automated system outputs. Observers ride instrumented jeepneys with mechanical hand counters to log actual boardings and alightings, while surveyors record static satellite coordinates at designated reference stops.

Open-Meteo Historical Archive: A public weather database providing long-term climate observations through web interfaces. FlowJeep queries this archive to obtain regional rainfall and temperature records for transit demand models.

OpenWeatherMap Interface: A cloud service that provides current atmospheric observations through network requests. FlowJeep requests live temperature, humidity, and precipitation data to feed contextual variables into passenger load forecasts.

Paratransit: Flexible, demand-responsive public transit services that operate without fixed timetables or formal terminal gates. In Metro Manila, individual owners and transport cooperatives operate traditional jeepneys to supply the primary paratransit network.

Random Forest Regressor: A machine learning algorithm that combines multiple decision trees to predict continuous numeric values. FlowJeep trains this model to estimate vehicle passenger loads from hour intervals, weather conditions, and route history.

R-Tree Spatial Snapping: An algorithmic method that maps arbitrary screen coordinates to the nearest valid road polyline segment using an RBush spatial index. FlowJeep snaps user-selected pickup coordinates to feasible roadside boarding locations before computing arrival duration.

Three-Tier Occupancy Status: A color-coded seating metric that classifies vehicle capacity into Available (under eighty percent), Near-Full (eighty to ninety-five percent), and Full (exceeding ninety-five percent) categories. FlowJeep calculates this badge from fused sensor counts and displays the status on commuter and driver screens.

YOLOv8n Object Detector: A compact convolutional neural network that detects person bounding boxes within camera image frames. The FlowJeep vision server runs this model on doorway snapshots to verify passenger crossings and correct optical beam miscounts.
"""

# Write Markdown
md_path = os.path.join('Paper', 'Chapter_1_Revised.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write(chapter_1_text)

# Build docx
doc = docx.Document()
for s in doc.sections:
    s.top_margin = Inches(1)
    s.bottom_margin = Inches(1)
    s.left_margin = Inches(1)
    s.right_margin = Inches(1)

lines = chapter_1_text.split('\n')
for line in lines:
    line = line.strip()
    if not line:
        continue
    if line.startswith('# '):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(line[2:])
        r.font.name = 'Arial'
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
    elif line.startswith('## '):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(line[3:])
        r.font.name = 'Arial'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 41, 59)
    elif line.startswith('### '):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(line[4:])
        r.font.name = 'Arial'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(51, 65, 85)
    else:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        if ':' in line and not line.startswith('Hypothesis') and not line.startswith('Null') and not line.startswith('Alternative') and not line.startswith('Figure'):
            parts = line.split(':', 1)
            if len(parts[0]) < 40 and not any(k in parts[0] for k in ['http', '1.', '2.', '3.', '4.', '5.']):
                r_bold = p.add_run(parts[0] + ':')
                r_bold.font.name = 'Arial'
                r_bold.font.size = Pt(10)
                r_bold.font.bold = True
                r_bold.font.color.rgb = RGBColor(30, 41, 59)
                r_rest = p.add_run(parts[1])
                r_rest.font.name = 'Arial'
                r_rest.font.size = Pt(10)
                r_rest.font.color.rgb = RGBColor(51, 65, 85)
            else:
                r = p.add_run(line)
                r.font.name = 'Arial'
                r.font.size = Pt(10)
                r.font.color.rgb = RGBColor(51, 65, 85)
        elif line.startswith('Hypothesis'):
            r = p.add_run(line)
            r.font.name = 'Arial'
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(15, 23, 42)
        else:
            r = p.add_run(line)
            r.font.name = 'Arial'
            r.font.size = Pt(10)
            r.font.color.rgb = RGBColor(51, 65, 85)

docx_path = os.path.join('Paper', 'Chapter_1_Revised.docx')
doc.save(docx_path)
print(f'Successfully compiled {md_path} and {docx_path}')

# Final strict audit
with open(md_path, encoding='utf-8') as f:
    text = f.read()
em_count = text.count('—') + text.count('--')
words = re.findall(r'\b[a-zA-Z]+ly\b', text, re.I)
allowed = {'early', 'family', 'apply', 'supply', 'rely', 'rally', 'july', 'poly'}
flagged = [w for w in words if w.lower() not in allowed]
print(f'Final Em dashes count: {em_count}')
print(f'Final Flagged -ly words count: {len(flagged)} ({set(flagged)})')
