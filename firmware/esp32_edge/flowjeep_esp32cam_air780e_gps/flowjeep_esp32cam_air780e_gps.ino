#include "esp_camera.h"
#include <HardwareSerial.h>
#include <TinyGPSPlus.h>
#include "soc/soc.h"
#include "soc/rtc_cntl_reg.h"
#include "mbedtls/base64.h"

// ===================== 0. TEST / PRODUCTION MODE =====================
// Set to false while bench testing GPS & IR logic without 4G/MQTT.
// Set to true when you want full 4G LTE upload to HiveMQ broker.
const bool ENABLE_MQTT_4G = true; 

// ===================== 1. PIN DEFINITIONS =====================
// Air780E 4G LTE Modem on HardwareSerial 2 (Air780)
#define AIR_RX_PIN        2   // ESP32 RX <- Air780E TX (IO2)
#define AIR_TX_PIN       16   // ESP32 TX -> Air780E RX (IO16)

// NEO-6M GPS Module on HardwareSerial 1 (Serial1)
#define GPS_RX_PIN       14   // ESP32 RX <- NEO-6M GPS TX (IO14)
#define GPS_TX_DUMMY     12   // Dummy TX for UART driver (IO12)

// Dual E18-D80NK Directional IR Sensors
#define IR1_PIN          13   // IR1 (Outer doorway beam) with 10k pull-up
#define IR2_PIN          15   // IR2 (Inner doorway beam) with 10k pull-up

// Status LED (Onboard Red LED on ESP32-CAM)
#define STATUS_LED_PIN   33   // Active-LOW

#define SENSOR_DETECTED  LOW
const unsigned long CROSSING_TIMEOUT_MS = 5000; // 5.0s window to cross both beams (increased for natural passenger movement)
const unsigned long TELEMETRY_INTERVAL  = 3000; // Print GPS & SIM telemetry every 3 seconds

// AI-Thinker OV2640 Camera Pinout
#define PWDN_GPIO_NUM     32
#define RESET_GPIO_NUM    -1
#define XCLK_GPIO_NUM      0
#define SIOD_GPIO_NUM     26
#define SIOC_GPIO_NUM     27
#define Y9_GPIO_NUM       35
#define Y8_GPIO_NUM       34
#define Y7_GPIO_NUM       39
#define Y6_GPIO_NUM       36
#define Y5_GPIO_NUM       21
#define Y4_GPIO_NUM       19
#define Y3_GPIO_NUM       18
#define Y2_GPIO_NUM        5
#define VSYNC_GPIO_NUM    25
#define HREF_GPIO_NUM     23
#define PCLK_GPIO_NUM     22

// ===================== 2. MQTT & CELLULAR CONFIG =====================
const char* BROKER     = "broker.hivemq.com";
const int   PORT       = 1883;
const char* CLIENT_ID  = "flowjeep-cam-0482-a1236azs";
#define TOPIC_BASE       "flowjeep/a1236azs/JEEP-NCR-0482"
const char* TOPIC_TEL  = TOPIC_BASE "/tel";
const char* TOPIC_IMG  = TOPIC_BASE "/img";

#define CHUNK_RAW_BYTES  768

// Serial 2 for Air780E Modem
HardwareSerial Air780(2);
TinyGPSPlus gps;
TinyGPSCustom satsInView(gps, "GPGSV", 3);

unsigned long irEntryCount       = 0;
unsigned long irExitCount        = 0;
int currentOccupancy             = 0;
const int TOTAL_SEATS            = 22;
unsigned long eventCounter       = 0;
unsigned long lastTelemetryPrint = 0;
unsigned long lastGpsMqttSend    = 0;
const unsigned long GPS_MQTT_INTERVAL = 3000; // Stream GPS to broker every 3s
bool mqttReady = false;

char payloadBuf[1600];

// ===================== 3. AT COMMAND HELPERS =====================
bool sendAT(const String& cmd, const char* expected = "OK", uint32_t timeoutMs = 3000) {
  while (Air780.available()) Air780.read();
  Air780.print(cmd + "\r\n");
  
  String resp = "";
  uint32_t start = millis();
  bool found = false;

  while (millis() - start < timeoutMs) {
    while (Air780.available()) resp += (char)Air780.read();
    if (resp.indexOf(expected) >= 0) { found = true; break; }
    if (resp.indexOf("ERROR") >= 0) break;
    delay(2);
  }

  Serial.println(">> " + cmd + (found ? "  [OK]" : "  [FAIL]"));
  if (!found && resp.length() > 0) Serial.println("Response: " + resp);
  return found;
}

bool initCellular() {
  Serial.printf("\n[Modem] Connecting to Air780E (ESP32 RX=%d, TX=%d)...\n", AIR_RX_PIN, AIR_TX_PIN);
  
  bool awake = false;
  for (int i = 0; i < 5; i++) {
    if (sendAT("AT", "OK", 1000)) { awake = true; break; }
    delay(300);
  }
  if (!awake) return false;

  sendAT("ATE0");
  
  if (!sendAT("AT+CPIN?", "READY", 3000)) {
    Serial.println("[Modem Error] SIM card not ready!");
    return false;
  }

  Serial.println("[Modem] Attaching to 4G LTE cellular data...");
  sendAT("AT+CGATT=1", "OK", 5000);
  return sendAT("AT+CGPADDR=1", "+CGPADDR", 5000);
}

bool connectMQTT() {
  Serial.println("[MQTT] Connecting to broker: " + String(BROKER));
  sendAT("AT+MDISCONNECT", "OK", 1000);
  sendAT("AT+MIPCLOSE", "OK", 1000);

  String cfg = String("AT+MCONFIG=\"") + CLIENT_ID + "\",\"\",\"\"";
  if (!sendAT(cfg, "OK", 3000)) return false;

  if (!sendAT(String("AT+MIPSTART=\"") + BROKER + "\"," + PORT, "CONNECT OK", 10000)) return false;

  return sendAT("AT+MCONNECT=1,60", "OK", 10000);
}

bool publishMQTT(const char* topic, const char* payload, uint32_t timeoutMs = 8000) {
  while (Air780.available()) Air780.read();
  Air780.printf("AT+MPUB=\"%s\",0,0,\"", topic);
  Air780.print(payload);
  Air780.print("\"\r\n");

  uint32_t start = millis();
  while (millis() - start < timeoutMs) {
    String resp = "";
    while (Air780.available()) resp += (char)Air780.read();
    if (resp.indexOf("OK") >= 0) return true;
    if (resp.indexOf("ERROR") >= 0) {
      Serial.println("[MQTT ERROR]: " + resp);
      return false;
    }
    delay(2);
  }
  return false;
}

// ===================== 4. GPS SERIAL MONITOR PRINTER =====================
void printGpsToSerial() {
  unsigned long chars   = gps.charsProcessed();
  unsigned long goodSnt = gps.passedChecksum();
  unsigned long badSnt  = gps.failedChecksum();
  int satsConnected     = gps.satellites.isValid() ? (int)gps.satellites.value() : 0;
  int satsView          = satsInView.isValid() ? atoi(satsInView.value()) : 0;
  bool hasFix           = gps.location.isValid() && (gps.location.age() < 2500);

  Serial.println("\n============== [NEO-6M GPS SATELLITE STATUS] ==============");
  Serial.printf("  Satellites in View      : %d (visible in sky)\n", satsView);
  Serial.printf("  Satellites Connected    : %d (locked in fix)\n", satsConnected);
  Serial.printf("  Good Sentences (Passed) : %lu\n", goodSnt);
  Serial.printf("  Corrupted Sentences     : %lu\n", badSnt);
  Serial.printf("  Total Characters Read   : %lu\n", chars);

  if (hasFix) {
    Serial.println("  Fix Status              : [3D FIX LOCKED]");
    Serial.printf("  Latitude, Longitude     : %.6f, %.6f\n", gps.location.lat(), gps.location.lng());
    Serial.printf("  Speed / Course          : %.1f km/h | %.1f deg\n", 
                  gps.speed.isValid() ? gps.speed.kmph() : 0.0,
                  gps.course.isValid() ? gps.course.deg() : 0.0);
    Serial.printf("  HDOP (Accuracy)         : %.2f\n", gps.hdop.isValid() ? gps.hdop.hdop() : 99.0);
    Serial.printf("  Google Maps             : https://maps.google.com/?q=%.6f,%.6f\n", 
                  gps.location.lat(), gps.location.lng());
  } else {
    Serial.println("  Fix Status              : [SEARCHING FOR SATELLITES]");
    if (chars == 0) {
      Serial.println("  >>> NOTICE: 0 bytes received on GPIO 14.");
      Serial.println("      1. Verify wire is on GPS pin marked 'TX' (NOT RX).");
      Serial.println("      2. Verify wire is on ESP32 Pin 6 (IO14).");
      Serial.println("      3. Verify GPS module red LED is ON.");
    } else if (goodSnt == 0 && chars > 50) {
      Serial.println("  >>> NOTICE: Characters arriving but no valid sentences. Check baud rate (default 9600).");
    } else if (satsView == 0) {
      Serial.println("  >>> NOTICE: 0 satellites in view. Move antenna near window or outdoors.");
    }
  }
  Serial.println("============================================================");
}

// Silent AT query helper for telemetry
String queryModem(const String& cmd, uint32_t timeoutMs = 400) {
  while (Air780.available()) Air780.read();
  Air780.print(cmd + "\r\n");
  String resp = "";
  uint32_t start = millis();
  while (millis() - start < timeoutMs) {
    while (Air780.available()) resp += (char)Air780.read();
    if (resp.indexOf("OK") >= 0 || resp.indexOf("ERROR") >= 0 || resp.indexOf("+CME ERROR") >= 0) break;
    delay(2);
  }
  return resp;
}

// ===================== 4b. SIM & MODEM STATUS PRINTER =====================
void printSimStatusToSerial() {
  Serial.println("================= [AIR780E SIM & 4G STATUS] =================");

  // 1. Basic AT Ping
  String ping = queryModem("AT", 150);
  if (ping.indexOf("OK") < 0) {
    Serial.println("  Modem Comms             : [OFFLINE / NOT RESPONDING]");
    Serial.printf ("  Configured Pins         : ESP32 RX = Pin %d | ESP32 TX = Pin %d\n", AIR_RX_PIN, AIR_TX_PIN);
    Serial.println("  Troubleshooting:");
    Serial.printf ("    1. Wire Air780E TX -> ESP32 Pin %d (IO%d)\n", AIR_RX_PIN, AIR_RX_PIN);
    Serial.printf ("    2. Wire Air780E RX -> ESP32 Pin %d (IO%d)\n", AIR_TX_PIN, AIR_TX_PIN);
    Serial.println("    3. Ensure common GND with ESP32 & 5V/VBAT power to Air780E.");
    Serial.println("============================================================\n");
    return;
  }
  Serial.println("  Modem Comms             : [ONLINE] (Air780E Responding)");

  // 2. SIM Card Detection (AT+CPIN?)
  String cpin = queryModem("AT+CPIN?", 400);
  String simState;
  if (cpin.indexOf("READY") >= 0) {
    simState = "[READY] (SIM Detected & Active)";
  } else if (cpin.indexOf("SIM PIN") >= 0) {
    simState = "[PIN LOCKED] (SIM PIN Required)";
  } else if (cpin.indexOf("SIM PUK") >= 0) {
    simState = "[PUK LOCKED] (SIM PUK Required)";
  } else {
    simState = "[NOT DETECTED / ERROR] (Check SIM Card Orientation)";
  }
  Serial.printf("  SIM Card Status         : %s\n", simState.c_str());

  // 3. Signal Quality (AT+CSQ)
  String csq = queryModem("AT+CSQ", 400);
  String sigStr = "Unknown";
  int idxCsq = csq.indexOf("+CSQ: ");
  if (idxCsq >= 0) {
    int commaIdx = csq.indexOf(',', idxCsq);
    if (commaIdx > idxCsq) {
      int rssi = csq.substring(idxCsq + 6, commaIdx).toInt();
      if (rssi == 99) {
        sigStr = "99 (No Signal / Searching)";
      } else if (rssi >= 20) {
        int dbm = -113 + (rssi * 2);
        sigStr = String(rssi) + "/31 (" + String(dbm) + " dBm - Excellent)";
      } else if (rssi >= 15) {
        int dbm = -113 + (rssi * 2);
        sigStr = String(rssi) + "/31 (" + String(dbm) + " dBm - Good)";
      } else if (rssi >= 10) {
        int dbm = -113 + (rssi * 2);
        sigStr = String(rssi) + "/31 (" + String(dbm) + " dBm - Fair)";
      } else if (rssi > 0) {
        int dbm = -113 + (rssi * 2);
        sigStr = String(rssi) + "/31 (" + String(dbm) + " dBm - Weak)";
      } else {
        sigStr = "0/31 (No Signal)";
      }
    }
  }
  Serial.printf("  Signal Quality (CSQ)    : %s\n", sigStr.c_str());

  // 4. Operator Name (AT+COPS?)
  String cops = queryModem("AT+COPS?", 600);
  int q1 = cops.indexOf('"');
  int q2 = cops.indexOf('"', q1 + 1);
  String oper = (q1 >= 0 && q2 > q1) ? cops.substring(q1 + 1, q2) : "Searching / Not Connected";
  Serial.printf("  Operator / Network      : %s\n", oper.c_str());

  // 5. LTE Network Registration (AT+CEREG?)
  String cereg = queryModem("AT+CEREG?", 400);
  String regStr = "Unknown";
  if (cereg.indexOf(",1") >= 0 || cereg.indexOf(": 1") >= 0) {
    regStr = "Registered (Home Network)";
  } else if (cereg.indexOf(",5") >= 0 || cereg.indexOf(": 5") >= 0) {
    regStr = "Registered (Roaming)";
  } else if (cereg.indexOf(",2") >= 0 || cereg.indexOf(": 2") >= 0) {
    regStr = "Searching for cell tower...";
  } else if (cereg.indexOf(",3") >= 0 || cereg.indexOf(": 3") >= 0) {
    regStr = "Registration Denied";
  } else if (cereg.indexOf(",0") >= 0 || cereg.indexOf(": 0") >= 0) {
    regStr = "Not Registered";
  }
  Serial.printf("  LTE Registration        : %s\n", regStr.c_str());

  // 6. Cellular IP Address (AT+CGPADDR=1)
  String cgp = queryModem("AT+CGPADDR=1", 400);
  int ipQ1 = cgp.indexOf('"');
  int ipQ2 = cgp.indexOf('"', ipQ1 + 1);
  String ipStr = (ipQ1 >= 0 && ipQ2 > ipQ1) ? cgp.substring(ipQ1 + 1, ipQ2) : "Detached (No IP yet)";
  Serial.printf("  Cellular IP Address     : %s\n", ipStr.c_str());
  Serial.println("============================================================\n");
}

// ===================== 4.5 CONTINUOUS GPS TELEMETRY =====================
static float lastKnownLat = 14.704400;
static float lastKnownLng = 121.004500;

void checkAndSendGpsTelemetry(bool forceNow = false) {
  if (!ENABLE_MQTT_4G || !mqttReady) return;

  if (forceNow || (millis() - lastGpsMqttSend >= GPS_MQTT_INTERVAL)) {
    lastGpsMqttSend = millis();

    if (gps.location.isValid() && gps.location.age() < 5000) {
      lastKnownLat = gps.location.lat();
      lastKnownLng = gps.location.lng();
    }

    float spd = gps.speed.isValid() ? gps.speed.kmph() : 0.0;
    float crs = gps.course.isValid() ? gps.course.deg() : 0.0;
    int sats  = gps.satellites.isValid() ? (int)gps.satellites.value() : 0;
    
    char telMsg[160];
    snprintf(telMsg, sizeof(telMsg), "T;JEEP-NCR-0482;%.6f;%.6f;%.1f;%.1f;%d;%d;%lu;%lu;%lu",
             lastKnownLat, lastKnownLng, spd, crs, sats, currentOccupancy, irEntryCount, irExitCount, millis() / 1000);
    publishMQTT(TOPIC_TEL, telMsg, 3000);
  }
}

// ===================== 5. PASSENGER PHOTO TRANSMISSION =====================
void transmitEventAndPhoto(camera_fb_t* fb, const char* eventId, const char* dirChar) {
  if (!fb) return;

  Serial.println("\n************************************************************");
  Serial.printf("  >>> [PHOTO CAPTURED] Event: %s | Action: %s <<<\n", 
                eventId, strcmp(dirChar, "E") == 0 ? "ENTRY" : "EXIT");
  Serial.printf("  Image Size    : %u bytes (JPEG QVGA 320x240)\n", fb->len);
  Serial.printf("  Internal DRAM : OK (Zero PSRAM usage)\n");
  Serial.printf("  Total IN      : %lu passengers\n", irEntryCount);
  Serial.printf("  Total OUT     : %lu passengers\n", irExitCount);

  if (!ENABLE_MQTT_4G || !mqttReady) {
    Serial.println("  (4G MQTT upload is currently disabled in test mode)");
    Serial.println("************************************************************\n");
    return;
  }

  uint16_t totalChunks = (fb->len + CHUNK_RAW_BYTES - 1) / CHUNK_RAW_BYTES;
  Serial.printf("  Uploading %u bytes in %u chunks over 4G LTE...\n", fb->len, totalChunks);

  // 1. Send Door Event Header
  char evtMsg[80];
  snprintf(evtMsg, sizeof(evtMsg), "E;%s;%s;%lu;%lu;%d;%lu", 
           eventId, dirChar, irEntryCount, irExitCount, currentOccupancy, millis() / 1000);
  publishMQTT(TOPIC_TEL, evtMsg);
  delay(80);

  // 2. Stream Image in Base64 Chunks
  for (uint16_t idx = 0; idx < totalChunks; idx++) {
    // Keep GPS buffer completely drained during photo upload so no sentences are lost
    while (Serial1.available()) gps.encode(Serial1.read());

    size_t offset = idx * CHUNK_RAW_BYTES;
    size_t chunkLen = (fb->len - offset < CHUNK_RAW_BYTES) ? (fb->len - offset) : CHUNK_RAW_BYTES;

    size_t olen = 0;
    int hdr = snprintf(payloadBuf, sizeof(payloadBuf), "I;%s;0;1;%u;%u;", eventId, idx, totalChunks);
    mbedtls_base64_encode((unsigned char*)(payloadBuf + hdr), sizeof(payloadBuf) - hdr - 1, &olen, fb->buf + offset, chunkLen);
    payloadBuf[hdr + olen] = 0;

    if (!publishMQTT(TOPIC_IMG, payloadBuf, 8000)) {
      Serial.printf("[Error] Failed sending chunk %u/%u\n", idx + 1, totalChunks);
      mqttReady = false;
      return;
    }
    Serial.printf("  > Chunk %u/%u sent over 4G LTE\n", idx + 1, totalChunks);
    delay(120);
  }

  // Immediately send fresh GPS position after photo upload
  checkAndSendGpsTelemetry(true);

  Serial.println(" [SUCCESS] Photo sent to local receiver!");
  Serial.println("************************************************************\n");
}

// ===================== 6. SETUP =====================
void setup() {
  WRITE_PERI_REG(RTC_CNTL_BROWN_OUT_REG, 0); // Disable Brownout detector
  Serial.begin(115200);
  delay(500);

  pinMode(STATUS_LED_PIN, OUTPUT);
  digitalWrite(STATUS_LED_PIN, HIGH); // LED OFF

  pinMode(IR1_PIN, INPUT); // 10k pull-up to 3.3V
  pinMode(IR2_PIN, INPUT); // 10k pull-up to 3.3V

  Serial.println("\n==============================================");
  Serial.println(" FlowJeep: GPS + Air780E SIM + Dual IR + CAM  ");
  Serial.printf (" Air780E RX = %d, TX = %d | GPS RX = %d        \n", AIR_RX_PIN, AIR_TX_PIN, GPS_RX_PIN);
  Serial.printf (" IR1 = Pin %d            | IR2 = Pin %d       \n", IR1_PIN, IR2_PIN);
  Serial.printf (" Mode: %s\n", ENABLE_MQTT_4G ? "LIVE 4G MQTT" : "BENCH TEST (MQTT OFF)");
  Serial.println("==============================================");

  // Hardware reset camera sensor
  pinMode(PWDN_GPIO_NUM, OUTPUT);
  digitalWrite(PWDN_GPIO_NUM, HIGH);
  delay(100);
  digitalWrite(PWDN_GPIO_NUM, LOW);
  delay(100);

  // 1. Camera Init in internal DRAM
  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer   = LEDC_TIMER_0;
  config.pin_d0       = Y2_GPIO_NUM;
  config.pin_d1       = Y3_GPIO_NUM;
  config.pin_d2       = Y4_GPIO_NUM;
  config.pin_d3       = Y5_GPIO_NUM;
  config.pin_d4       = Y6_GPIO_NUM;
  config.pin_d5       = Y7_GPIO_NUM;
  config.pin_d6       = Y8_GPIO_NUM;
  config.pin_d7       = Y9_GPIO_NUM;
  config.pin_xclk     = XCLK_GPIO_NUM;
  config.pin_pclk     = PCLK_GPIO_NUM;
  config.pin_vsync    = VSYNC_GPIO_NUM;
  config.pin_href     = HREF_GPIO_NUM;
  config.pin_sccb_sda = SIOD_GPIO_NUM;
  config.pin_sccb_scl = SIOC_GPIO_NUM;
  config.pin_pwdn     = PWDN_GPIO_NUM;
  config.pin_reset    = RESET_GPIO_NUM;
  config.xclk_freq_hz = 10000000;
  config.pixel_format = PIXFORMAT_JPEG;
  config.frame_size   = FRAMESIZE_QVGA;       // 320x240 (~4KB - 5KB)
  config.jpeg_quality = 16;
  config.fb_count     = 1;
  config.fb_location  = CAMERA_FB_IN_DRAM;
  config.grab_mode    = CAMERA_GRAB_LATEST;

  if (esp_camera_init(&config) != ESP_OK) {
    Serial.println("[Error] Camera init failed!");
  } else {
    Serial.println("[Camera] Initialized in warm standby mode.");
  }

  // 2. NEO-6M GPS Init on Serial1 (RX=Pin 14, TX=Pin 12 dummy, 9600 baud)
  Serial1.begin(9600, SERIAL_8N1, GPS_RX_PIN, GPS_TX_DUMMY);
  Serial.printf("[GPS] Listening on GPIO %d at 9600 baud...\n", GPS_RX_PIN);

  // 3. Air780E SIM Modem Init (HardwareSerial 2: RX=Pin 2, TX=Pin 16)
  Air780.setRxBufferSize(2048);
  Air780.begin(115200, SERIAL_8N1, AIR_RX_PIN, AIR_TX_PIN);
  delay(100);
  Air780.print("ATE0\r\n"); // Turn off command echoing for clean replies
  delay(50);
  while (Air780.available()) Air780.read();

  if (ENABLE_MQTT_4G) {
    delay(2000);
    if (initCellular()) {
      mqttReady = connectMQTT();
      if (mqttReady) {
        Serial.println("\n[SYSTEM READY] 4G LTE & MQTT Connected! Listening for passengers...\n");
        digitalWrite(STATUS_LED_PIN, LOW); // LED ON
      }
    }
  } else {
    digitalWrite(STATUS_LED_PIN, LOW); // LED ON
    Serial.println("\n[SYSTEM READY] Bench Test Mode Active (4G MQTT bypassed).");
    Serial.println("GPS telemetry, SIM card diagnostics, and IR cameras are ACTIVE.\n");
  }
}

// ===================== 7. NON-BLOCKING DOORWAY FSM =====================
enum DoorState {
  DOOR_IDLE,
  DOOR_WAIT_ENTRY,   // IR1 tripped (outer), waiting for IR2 (inner)
  DOOR_WAIT_EXIT,    // IR2 tripped (inner), waiting for IR1 (outer)
  DOOR_WAIT_CLEAR    // Event processed, waiting for passenger to clear sensors
};

DoorState doorState = DOOR_IDLE;
unsigned long doorTimer = 0;

// ===================== 8. MAIN LOOP =====================
void loop() {
  // 1. Continuously feed incoming GPS NMEA bytes to TinyGPSPlus (Never starved)
  while (Serial1.available()) {
    gps.encode(Serial1.read());
  }

  // 2. Continuous 4G GPS Telemetry Streaming (Every 3 seconds - NEVER STOPS)
  checkAndSendGpsTelemetry(false);

  // 3. Periodic Diagnostics to Serial Monitor (Every 3 seconds)
  if (millis() - lastTelemetryPrint >= TELEMETRY_INTERVAL) {
    lastTelemetryPrint = millis();
    printGpsToSerial();
    printSimStatusToSerial();
    while (Serial1.available()) gps.encode(Serial1.read());
  }

  // 4. Fully Non-Blocking Directional IR State Machine
  bool ir1 = (digitalRead(IR1_PIN) == SENSOR_DETECTED);
  bool ir2 = (digitalRead(IR2_PIN) == SENSOR_DETECTED);

  switch (doorState) {
    case DOOR_IDLE:
      if (ir1 && !ir2) {
        doorState = DOOR_WAIT_ENTRY;
        doorTimer = millis();
        Serial.println("\n[IR DETECT] IR1 tripped (Outer) -> Waiting for IR2 (Inner doorway)...");
      } else if (ir2 && !ir1) {
        doorState = DOOR_WAIT_EXIT;
        doorTimer = millis();
        Serial.println("\n[IR DETECT] IR2 tripped (Inner) -> Waiting for IR1 (Outer doorway)...");
      }
      break;

    case DOOR_WAIT_ENTRY:
      if (ir2) {
        Serial.println("[IR DETECT] IR2 tripped! Entry confirmed. Capturing photo...");
        camera_fb_t* fb = esp_camera_fb_get();

        irEntryCount++;
        eventCounter++;
        char eventId[16];
        snprintf(eventId, sizeof(eventId), "EVT%04lu", eventCounter);
        Serial.printf(">>> [CONFIRMED ENTRY (+1)] Total In: %lu | Out: %lu <<<\n", irEntryCount, irExitCount);

        if (fb) {
          transmitEventAndPhoto(fb, eventId, "E");
          esp_camera_fb_return(fb);
        }
        doorState = DOOR_WAIT_CLEAR;
      } else if (millis() - doorTimer >= CROSSING_TIMEOUT_MS) {
        Serial.println("[CANCELLED] Timeout: IR1 was tripped, but IR2 never followed within 5s.");
        doorState = DOOR_WAIT_CLEAR;
      }
      break;

    case DOOR_WAIT_EXIT:
      if (ir1) {
        Serial.println("[IR DETECT] IR1 tripped! Exit confirmed. Capturing photo...");
        camera_fb_t* fb = esp_camera_fb_get();

        irExitCount++;
        eventCounter++;
        char eventId[16];
        snprintf(eventId, sizeof(eventId), "EVT%04lu", eventCounter);
        Serial.printf(">>> [CONFIRMED EXIT (-1)] Total In: %lu | Out: %lu <<<\n", irEntryCount, irExitCount);

        if (fb) {
          transmitEventAndPhoto(fb, eventId, "X");
          esp_camera_fb_return(fb);
        }
        doorState = DOOR_WAIT_CLEAR;
      } else if (millis() - doorTimer >= CROSSING_TIMEOUT_MS) {
        Serial.println("[CANCELLED] Timeout: IR2 was tripped, but IR1 never followed within 5s.");
        doorState = DOOR_WAIT_CLEAR;
      }
      break;

    case DOOR_WAIT_CLEAR:
      // When both beams are no longer obstructed, transition back to IDLE
      if (!ir1 && !ir2) {
        doorState = DOOR_IDLE;
        Serial.println("[READY] Sensors clear. Ready for next passenger.\n");
      }
      break;
  }

  // 5. Modem Connection Watchdog
  if (ENABLE_MQTT_4G) {
    static unsigned long lastKeepAlive = 0;
    if (millis() - lastKeepAlive > 30000) {
      lastKeepAlive = millis();
      if (!mqttReady) {
        Serial.println("[MQTT] Connection dropped, reconnecting...");
        if (initCellular()) mqttReady = connectMQTT();
      }
    }
  }

  delay(2);
}
