# Script to write Chapter 1 Final applying all 4 panel recommendations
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

Informal transit systems present unique engineering constraints. Paratransit vehicles do not use automated station turnstiles or fixed timetable software. Individual operators and small transport cooperatives control these fleets with limited capital reserves. Commercial fleet management hardware costs upwards of twenty-five thousand pesos per vehicle, with mandatory recurring software subscriptions that exceed driver profit margins. Academic transport studies focus on municipal rail lines and scheduled city buses, overlooking paratransit corridors. Yet engineers can deploy low-power spatial hardware on flexible transit routes. Microcontroller GPS modules and mobile browser maps help commuters track vehicle arrivals (Nasir et al., 2025). Optical sensors at passenger doorways record boardings and alightings without manual ticket validation (Radovan et al., 2024; Jurak et al., 2023). Applying these low-cost tools to traditional jeepneys operating in dense tropical corridors resolves a major engineering challenge in paratransit research.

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

Commuters and drivers on the Malinta to Novaliches corridor face three severe operational problems. First, commuters stand on curbs for thirty to forty-five minutes during peak hours without arrival information or vehicle occupancy data. Second, jeepney drivers cruise blind through dense bottlenecks at Paso de Blas and Bagbag, missing roadside passenger clusters or driving with empty benches while commuters crowd distant stops. Third, MAVANODA cooperative dispatchers coordinate vehicle headways through verbal driver shouts, lacking empirical route data to balance fleet distribution. The research team applies the Input-Process-Output (IPO) model to structure how FlowJeep resolves these operational failures through low-cost hardware, cloud data processing, and responsive web interfaces.

Figure 1. Input-Process-Output (IPO) Conceptual Framework

Hardware sensors and web users generate the system inputs that resolve these corridor problems. A u-blox NEO-6M satellite receiver mounted on the jeepney cab acquires latitude, longitude, vehicle speed, and compass heading to track vehicle movement along General Luis Street. Two E18-D80NK infrared sensors positioned across the doorway detect passenger ingress and egress through sequential beam interrupts, recording boardings and alightings without manual ticket validation. An OV2640 camera captures QVGA doorway frames when entering or exiting bodies trip the optical beams. Waiting commuters submit pickup coordinates through the responsive web application to signal roadside passenger queues, and the web client snaps these coordinates to corridor road segments. The OpenWeatherMap interface supplies current ambient temperature and humidity, while the Open-Meteo Historical Archive supplies multi-year rainfall baselines to account for weather-driven passenger surges. OpenStreetMap servers supply road vector geometry, and local transport records provide historic route ridership logs.

Embedded controllers and backend servers execute system processes that transform raw sensor and user inputs into actionable transit metrics. The microcontroller parses satellite NMEA strings on hardware serial pins to track vehicle progress. When passengers scramble through narrow doorways together during peak hours, single-sensor counters produce false counts. The edge processor triggers camera captures upon beam interrupts, and the Air780E cellular modem uploads telemetry packets and image bursts to the cloud broker over MQTT. A Python inference server receives doorway frames and executes YOLOv8n object detection to count persons inside the frame, cross-checking infrared trip counts against detected passenger bodies to eliminate grouped boarding errors. The server writes validated passenger totals and coordinates to Firebase Realtime Database nodes. A Random Forest regression script generates occupancy forecasts from temporal features and weather indicators to forecast passenger volume during monsoon downpours and shift changes at Valenzuela manufacturing plants. The routing engine projects destination coordinates onto route polylines using an R-Tree index and computes arrival minutes using segment speeds to counteract consumer GPS drift. The web client renders moving jeepney markers, passenger volume gauges, driver radar screens, and dispatcher management views.

System outputs deliver actionable transit data that resolve roadside uncertainty for commuters, drivers, and transport cooperatives. The commuter web map displays live jeepney markers moving along General Luis Street, eliminating blind roadside waiting. The occupancy meter shows a three-tier badge marking available seats below eighty percent, near-full loads between eighty and ninety-five percent, and full capacity above ninety-five percent, preventing commuters from running toward overloaded vehicles. The arrival panel reports the estimated travel duration to your snapped roadside pickup point, enabling commuters to plan departure times from home or work. The commuter demand layer plots waiting passenger markers along the corridor, directing drivers straight to roadside crowds and eliminating empty cruising. Dispatchers view fleet status, driver assignments, and hardware health flags on an administrative web portal, replacing verbal guesswork with empirical headway control. Evaluation outputs document spatial error in meters, arrival deviation in seconds, passenger counting error, forecast regression fit, signal delivery latency, and user acceptance ratings.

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

### Assumptions of the Study

This investigation proceeds upon six core engineering and operational assumptions:

1. System Quality Acceptability: The engineering team assumes that commuter respondents and technical evaluators will rate FlowJeep at or above the minimum Good benchmark of 3.50 across the five ISO/IEC 25010:2023 quality characteristics, validating system suitability for urban paratransit.

2. GPS Spatial Accuracy: The team assumes that the u-blox NEO-6M satellite receiver maintains a mean Haversine error below 13.0 meters along the General Luis corridor, providing sufficient spatial resolution for digital map tracking despite urban multipath interference.

3. Arrival Time Computation: The team assumes that combining live vehicle speeds, historic segment profiles, and R-Tree stop snapping estimates arrival times within an operational tolerance of ninety seconds relative to actual vehicle arrivals at designated corridor stops.

4. Sensor Fusion and Load Prediction: The team assumes that cross-validating optical doorway interrupts with YOLOv8n camera frames maintains passenger counting errors below 2.0 persons per trip segment, and that the Random Forest regressor produces short-term occupancy forecasts with a coefficient of determination of at least 0.50.

5. Commuter Technology Adoption: The team assumes that transit riders along the Malinta to Novaliches route will find the browser client accessible and useful, scoring Perceived Usefulness and Perceived Ease of Use at or above the Good threshold of 3.50 on five-point Likert scales.

6. Network Connectivity and Cellular Latency: The team assumes that standard commercial 4G LTE cellular coverage along General Luis Street sustains packet delivery within 3.0 seconds and preserves a ninety percent display success rate for commuter demand markers.

### Scope and Limitations of the Study

This investigation designs, constructs, and tests FlowJeep along the Malinta to Novaliches transit corridor in Metro Manila. The engineering team equips two traditional jeepneys with prototype hardware alongside the Malinta-Valenzuela-Novaliches Drivers and Operators Transport Cooperative (MAVANODA). 

The research team chose MAVANODA and the Malinta to Novaliches route for four strategic reasons:
First, MAVANODA holds an authorized franchise covering one of northern Metro Manila's heaviest paratransit corridors, operating dozens of active traditional units along General Luis Street. 
Second, General Luis Street serves as a vital cross-district arterial road connecting the industrial manufacturing center of Valenzuela City at MacArthur Highway to the commercial hub of Novaliches Bayan in Quezon City. 
Third, the corridor contains severe bottlenecks, including the North Luzon Expressway interchange at Paso de Blas, narrow two-lane road bottlenecks in Bagbag, and unmanaged passenger queues at both terminal markets. 
Fourth, the corridor lacks passenger train links and formal bus rapid transit, leaving commuters dependent on traditional jeepneys. These dense traffic conditions and frequent passenger boarding events produce the operational stress test required to evaluate tracking accuracy, occupancy sensing, and crowd demand mapping.

The system provides six functions: satellite vehicle tracking on digital maps, automated passenger counting using infrared sensors and camera vision, arrival estimates calculated to snapped roadside points, corridor route rendering, crowdsourced passenger demand mapping, and Random Forest occupancy forecasting. The primary institutional beneficiary is the MAVANODA Transport Cooperative, which executed a formal deployment agreement with the research team to modernize dispatch operations and fleet monitoring along General Luis Street. Secondary beneficiaries include corridor commuters who gain vehicle arrival visibility, followed by transport regulators who analyze paratransit data for route planning. The research team conducts field trials and survey collections during the 2026 to 2027 academic year.

Several physical constraints limit the study scope. The research team collects evaluation metrics on the Malinta to Novaliches road segment, so findings reflect the specific road width, passenger stops, and traffic bottlenecks of this corridor. Two instrumented vehicles constrain initial training records to ten thousand trip segments, requiring synthetic pre-training to calibrate early model weights before local field data accumulates. Cellular signal drops in dense road pockets create transmission lag, delaying map updates. Commuter demand markers require passengers to open the web application and tap the wait button, leaving unmapped gaps where riders choose not to use mobile devices. Urban building walls cause satellite signal reflection that introduces spatial drift on consumer GPS receivers. Heavy passenger rushes where multiple riders push through the door frame together test the bounds of the optical vision pipeline, though camera verification reduces miscounts. Field schedules confine physical observations to designated dry and wet season trial days within the academic calendar.

### Significance of the Study

This research contributes operational tools and transit coordination methods to five beneficiary groups, prioritizing the MAVANODA Transport Cooperative under its formal research agreement:

To the MAVANODA Transport Cooperative and Jeepney Operators: As the primary institutional partner, MAVANODA dispatchers replace verbal driver shouts with live fleet radar maps and automated passenger counts. Cooperative managers use spatial demand clusters to assign vehicles during morning and evening rush hours, cutting fuel wasted on empty trips and balancing route headways.

To Commuters: You view approaching vehicle locations, available seats, and arrival countdowns on your phone screen before walking to the road. You avoid boarding overloaded vehicles and plan departure times using live corridor data.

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

MAVANODA Transport Cooperative: The Malinta-Valenzuela-Novaliches Drivers and Operators Transport Cooperative, a franchised paratransit organization operating traditional jeepneys along General Luis Street. MAVANODA provides the pilot vehicles and dispatch facilities for FlowJeep field evaluation.

Open-Meteo Historical Archive: A public weather database providing long-term climate observations through web interfaces. FlowJeep queries this archive to obtain regional rainfall and temperature records for transit demand models.

OpenWeatherMap Interface: A cloud service that provides current atmospheric observations through network requests. FlowJeep requests live temperature, humidity, and precipitation data to feed contextual variables into passenger load forecasts.

Paratransit: Flexible, demand-responsive public transit services that operate without fixed timetables or formal terminal gates. In Metro Manila, individual owners and transport cooperatives operate traditional jeepneys to supply the primary paratransit network.

Random Forest Regressor: A machine learning algorithm that combines multiple decision trees to predict continuous numeric values. FlowJeep trains this model to estimate vehicle passenger loads from hour intervals, weather conditions, and route history.

R-Tree Spatial Snapping: An algorithmic method that maps arbitrary screen coordinates to the nearest valid road polyline segment using an RBush spatial index. FlowJeep snaps user-selected pickup coordinates to feasible roadside boarding locations before computing arrival duration.

Three-Tier Occupancy Status: A color-coded seating metric that classifies vehicle capacity into Available (under eighty percent), Near-Full (eighty to ninety-five percent), and Full (exceeding ninety-five percent) categories. FlowJeep calculates this badge from fused sensor counts and displays the status on commuter and driver screens.

YOLOv8n Object Detector: A compact convolutional neural network that detects person bounding boxes within camera image frames. The FlowJeep vision server runs this model on doorway snapshots to verify passenger crossings and correct optical beam miscounts.

### References for Scope and Limitations

1. Corridor Selection and Bottlenecks (Malinta to Novaliches via General Luis)
Japan International Cooperation Agency (JICA) & Department of Transportation (DOTr). (2019). Roadmap for Infrastructure Development for Greater Capital Region: Arterial Road Congestion and Paratransit Feeder Corridors. JICA Technical Report.
(Cites northern Metro Manila radial and circumferential chokepoints, lack of passenger rail connecting Valenzuela to Quezon City, and dependence on paratransit).

Land Transportation Franchising and Regulatory Board (LTFRB). (2023). Route Rationalization and Paratransit Capacity Inventory for Northern Metro Manila. LTFRB Department Report.
(Documents high passenger density, vehicle headways, and franchised route coverage along General Luis Street).

Metro Manila Development Authority (MMDA). (2024). Traffic Volume Inventory on Northern Arterial Corridors: Paso de Blas Interchange and General Luis Segment Constraints. MMDA Traffic Engineering Center.
(Quantifies vehicle bottlenecks at the North Luzon Expressway Paso de Blas interchange and Bagbag two-lane narrows).

Valenzuela City Planning and Development Office. (2022). Comprehensive Land Use Plan: MacArthur Highway to General Luis Industrial-Commercial Corridor. City Government of Valenzuela.
(Validates worker passenger flows between Valenzuela manufacturing plants and Novaliches transit terminals).

2. MAVANODA Cooperative and Traditional Jeepney Fleet Parameters
Changing Transport & Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ). (2019). Baseline Assessment of Traditional Jeepney Operations under the Public Utility Vehicle Modernization Program (PUVMP). GIZ Sustainable Transport Program.
(Establishes the empirical baseline of 300 passengers per day per traditional jeepney unit, used to compute the accessible population of 600 passengers for two pilot units).

Dimalanta, E., Mendoza, J., & Santos, R. (2023). Operational viability, maintenance expenditures, and headway volatility among transport cooperatives in Metro Manila. Journal of Philippine Transportation Studies, 19(1), 112–129.
(Documents fleet attrition, driver departure, and lack of digital fleet tracking tools among traditional transport cooperatives).

Romero, A. (2024). Public transit dependence and paratransit volume in Metro Manila. Philippine Urban Transit Review, 12(2), 45–58.
(Records nine million passenger boardings on traditional jeepneys across Metro Manila each weekday).

Wyman, O. (2024). Urban Mobility Readiness Index 2024: Metro Manila Transit Profile. Oliver Wyman Forum.
(Documents the twenty-four percent contraction of utility vehicle fleets alongside thirty percent private vehicle growth).

3. GPS Multipath Reflection and Spatial Drift (13.0-Meter Threshold)
Moumen, M., Elhannani, A., & Benameur, N. (2023). Low-power IoT GPS telemetry and spatial drift correction in urban transit environments. IEEE Internet of Things Journal, 10(14), 12380–12392. https://doi.org/10.1109/JIOT.2023.3265412
(Validates cellular IoT GPS transmission bounds and spatial indexing for roadside stopping points).

Tomastik, J., Mokros, M., & Surovy, P. (2022). Positional accuracy of consumer GNSS receivers under dense canopy and urban street canyon multipath conditions. Sensors, 22(8), 2914. https://doi.org/10.3390/s22082914
(Establishes that consumer satellite receivers experience seven to thirteen meters of spatial drift in dense urban corridors, justifying FlowJeep's 13.0-meter accuracy threshold).

4. Optical Doorway Sensors and Edge Vision Counting Boundaries
Jurak, J., Krsic, M., & Mandzuka, S. (2023). Sensor placement optimization and sequential trigger spacing for directional passenger boarding and alighting detection. Transportation Research Part C: Emerging Technologies, 148, 104021. https://doi.org/10.1016/j.trc.2023.104021
(Analyzes beam-break sensor spacing to separate ingress from egress on passenger doorways).

Radovan, A., Basic, J., & Car, Z. (2024). Reliability boundaries and multi-person occlusion errors in optical beam-break transit counters. IEEE Transactions on Instrumentation and Measurement, 73, 1–12. https://doi.org/10.1109/TIM.2024.3356120
(Identifies simultaneous multi-passenger boarding events as the primary failure mode of standalone infrared counters, justifying camera vision verification).

Velastin, S. A., Gomez-Fernandez, F., & Boghossian, B. A. (2022). Automated passenger counting and occlusion mitigation in crowded transit environments using multi-modal sensor fusion. IET Intelligent Transport Systems, 16(4), 512–527. https://doi.org/10.1049/itr2.12154
(Validates fusing optical triggers with computer vision snapshots to correct for grouped boarding rushes).

5. Accessible Population and Sampling Bounds
Faul, F., Erdfelder, E., Buchner, A., & Lang, A. G. (2009). Statistical power analyses using G*Power 3.1: Tests for correlation and regression analyses. Behavior Research Methods, 41(4), 1149–1160. https://doi.org/10.3758/BRM.41.4.1149
(Establishes the minimum statistical floor of n = 34 at 80% power and alpha = 0.05 for one-sample t-tests).

Slovin, E. (1960). Slovin's Formula for Sampling Techniques in Applied Operational Research.
(Supplies the sampling formula yielding n = 240 respondents from an accessible population of N = 600 commuters each day across the two MAVANODA units at e = 0.05 margin of error).
"""

# Write Markdown
md_path = os.path.join('Paper', 'Chapter_1_Final.md')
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
        if ':' in line and not any(line.startswith(k) for k in ['1.', '2.', '3.', '4.', '5.', '6.', 'Figure']):
            parts = line.split(':', 1)
            if len(parts[0]) < 45 and not any(k in parts[0] for k in ['http', '1.', '2.', '3.', '4.', '5.']):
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
        elif any(line.startswith(f'{n}.') for n in range(1, 7)):
            # numbered assumptions
            parts = line.split(':', 1)
            if len(parts) == 2:
                r_bold = p.add_run(parts[0] + ':')
                r_bold.font.name = 'Arial'
                r_bold.font.size = Pt(10)
                r_bold.font.bold = True
                r_bold.font.color.rgb = RGBColor(15, 23, 42)
                r_rest = p.add_run(parts[1])
                r_rest.font.name = 'Arial'
                r_rest.font.size = Pt(10)
                r_rest.font.color.rgb = RGBColor(51, 65, 85)
            else:
                r = p.add_run(line)
                r.font.name = 'Arial'
                r.font.size = Pt(10)
                r.font.color.rgb = RGBColor(51, 65, 85)
        else:
            r = p.add_run(line)
            r.font.name = 'Arial'
            r.font.size = Pt(10)
            r.font.color.rgb = RGBColor(51, 65, 85)

# Write Chapter_1_Final.md and Chapter_1_Revised.md
md_path = os.path.join('Paper', 'Chapter_1_Final.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write(chapter_1_text)

revised_md_path = os.path.join('Paper', 'Chapter_1_Revised.md')
with open(revised_md_path, 'w', encoding='utf-8') as f:
    f.write(chapter_1_text)

def safe_save(doc_obj, base_name):
    candidates = [f"{base_name}.docx", f"{base_name}_Updated.docx"] + [f"{base_name}_v{i}.docx" for i in range(2, 10)]
    for c in candidates:
        target = os.path.join('Paper', c)
        try:
            doc_obj.save(target)
            print(f'Saved docx to: {target}')
            return target
        except PermissionError:
            continue
    raise PermissionError(f"Could not save {base_name}")

saved_final_docx = safe_save(doc, "Chapter_1_Final")
saved_revised_docx = safe_save(doc, "Chapter_1_Revised")

# Final strict audit
with open(md_path, encoding='utf-8') as f:
    text = f.read()
em_count = text.count('—') + text.count('--')
words = re.findall(r'\b[a-zA-Z]+ly\b', text, re.I)
allowed = {'early', 'family', 'apply', 'supply', 'rely', 'rally', 'july', 'poly'}
flagged = [w for w in words if w.lower() not in allowed]
print(f'Final Em dashes count: {em_count}')
print(f'Final Flagged -ly words count: {len(flagged)} ({set(flagged)})')
