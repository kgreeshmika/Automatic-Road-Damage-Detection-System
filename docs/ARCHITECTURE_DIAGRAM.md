# 🏗️ System Architecture Diagram

## Complete System Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     ROAD DAMAGE DETECTION SYSTEM                        │
│                          Streamlit Web Application                       │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
        ┌───────────▼──────────┐      ┌────────────▼─────────────┐
        │   PUBLIC ACCESS      │      │     ADMIN ACCESS         │
        │   (No Login)         │      │   (Login Required)       │
        └──────────────────────┘      └──────────────────────────┘
                    │                               │
        ┌───────────┴───────────┐       ┌──────────┴──────────┐
        │                       │       │                     │
┌───────▼────────┐  ┌──────────▼──────┐│  ┌─────────────────▼──────────┐
│     HOME       │  │ IMAGE DETECTION ││  │      DASHBOARD             │
│   (app.py)     │  │  (2_Image       ││  │   (4_Dashboard.py)         │
│                │  │   Detection.py) ││  │                            │
│ - Welcome      │  │                 ││  │ - Analytics                │
│ - Features     │  │ - Upload Image  ││  │ - Statistics               │
│ - Admin Info   │  │ - AI Detection  ││  │ - Charts                   │
└────────────────┘  │ - Save Results  ││  │ - Trends                   │
                    └─────────────────┘│  └────────────────────────────┘
                                       │
┌──────────────────────────────────┐  │  ┌────────────────────────────┐
│   CITIZEN REPORTING              │  │  │   DETECTION HISTORY        │
│   (6_Citizen Reporting.py)       │  │  │   (3_Detection History.py) │
│                                  │  │  │                            │
│ - Submit Report                  │  │  │ - View All Detections      │
│ - Upload Photo                   │  │  │ - Filter & Search          │
│ - Add Location                   │  │  │ - Update Status            │
│ - Set Priority                   │  │  │ - Delete Records           │
└──────────────────────────────────┘  │  └────────────────────────────┘
                                       │
                                       │  ┌────────────────────────────┐
                                       │  │      MAP VIEW              │
                                       │  │   (5_Map View.py)          │
                                       │  │                            │
                                       │  │ - Interactive Map          │
                                       │  │ - AI Detections            │
                                       │  │ - Citizen Reports          │
                                       │  │ - Heatmap                  │
                                       │  └────────────────────────────┘
                                       │
                                       │  ┌────────────────────────────┐
                                       └─►│  CITIZEN REPORTS ADMIN     │
                                          │  (7_Citizen Reports        │
                                          │   Admin.py)                │
                                          │                            │
                                          │ - Review Reports           │
                                          │ - View Images              │
                                          │ - Update Status            │
                                          │ - Mark Resolved            │
                                          └────────────────────────────┘
                                                      │
                    ┌─────────────────────────────────┴─────────────────┐
                    │                                                   │
        ┌───────────▼──────────┐                          ┌────────────▼────────┐
        │  AUTHENTICATION      │                          │   DATABASE LAYER    │
        │     (auth.py)        │                          │ (database_enhanced  │
        │                      │                          │       .py)          │
        │ - Login/Logout       │                          │                     │
        │ - Session Management │                          │ - CRUD Operations   │
        │ - Access Control     │                          │ - Query Functions   │
        │ - Password Hashing   │                          │ - Status Updates    │
        └──────────────────────┘                          └─────────────────────┘
                                                                      │
                    ┌─────────────────────────────────────────────────┴──────┐
                    │                                                        │
        ┌───────────▼──────────┐                              ┌──────────────▼─────────┐
        │   SQLite DATABASE    │                              │    FILE STORAGE        │
        │ (pothole_detection   │                              │                        │
        │       .db)           │                              │                        │
        │                      │                              │                        │
        │ ┌──────────────────┐ │                              │ ┌────────────────────┐ │
        │ │   detections     │ │                              │ │    uploads/        │ │
        │ │                  │ │                              │ │  - uploaded_*.png  │ │
        │ │ - AI detection   │ │                              │ │  - citizen_*.png   │ │
        │ │   records        │ │                              │ └────────────────────┘ │
        │ └──────────────────┘ │                              │                        │
        │                      │                              │ ┌────────────────────┐ │
        │ ┌──────────────────┐ │                              │ │    detected/       │ │
        │ │ citizen_reports  │ │                              │ │  - detected_*.png  │ │
        │ │                  │ │                              │ │  (AI annotated)    │ │
        │ │ - Citizen        │ │                              │ └────────────────────┘ │
        │ │   submissions    │ │                              │                        │
        │ └──────────────────┘ │                              └────────────────────────┘
        │                      │
        │ ┌──────────────────┐ │
        │ │ repair_history   │ │
        │ │                  │ │
        │ │ - Status change  │ │
        │ │   tracking       │ │
        │ └──────────────────┘ │
        └──────────────────────┘
```

---

## Data Flow Diagrams

### 1. AI Detection Flow

```
┌─────────────┐
│   CITIZEN   │
│   (Public)  │
└──────┬──────┘
       │
       │ 1. Upload Image
       ▼
┌─────────────────────┐
│  IMAGE DETECTION    │
│       PAGE          │
└──────┬──────────────┘
       │
       │ 2. Process with YOLOv8
       ▼
┌─────────────────────┐
│   AI MODEL          │
│   (YOLOv8)          │
└──────┬──────────────┘
       │
       │ 3. Return Detections
       ▼
┌─────────────────────┐
│  SEVERITY           │
│  CALCULATION        │
└──────┬──────────────┘
       │
       │ 4. User Saves
       ▼
┌─────────────────────┐
│  DATABASE           │
│  (detections table) │
└──────┬──────────────┘
       │
       │ 5. Store Images
       ▼
┌─────────────────────┐
│  FILE STORAGE       │
│  uploads/ detected/ │
└─────────────────────┘
```

### 2. Citizen Report Flow

```
┌─────────────┐
│   CITIZEN   │
│   (Public)  │
└──────┬──────┘
       │
       │ 1. Fill Form
       ▼
┌─────────────────────┐
│  CITIZEN REPORTING  │
│       PAGE          │
└──────┬──────────────┘
       │
       │ 2. Submit Report
       ▼
┌─────────────────────┐
│  VALIDATION         │
└──────┬──────────────┘
       │
       │ 3. Save to DB
       ▼
┌─────────────────────┐
│  DATABASE           │
│ (citizen_reports)   │
└──────┬──────────────┘
       │
       │ 4. Store Image
       ▼
┌─────────────────────┐
│  FILE STORAGE       │
│     uploads/        │
└──────┬──────────────┘
       │
       │ 5. Admin Reviews
       ▼
┌─────────────────────┐
│  CITIZEN REPORTS    │
│    ADMIN PAGE       │
└──────┬──────────────┘
       │
       │ 6. Update Status
       ▼
┌─────────────────────┐
│  DATABASE UPDATE    │
└─────────────────────┘
```

### 3. Admin Authentication Flow

```
┌─────────────┐
│    ADMIN    │
└──────┬──────┘
       │
       │ 1. Access Admin Page
       ▼
┌─────────────────────┐
│  AUTHENTICATION     │
│      CHECK          │
└──────┬──────────────┘
       │
       ├─── Not Authenticated ───┐
       │                         │
       │                         ▼
       │              ┌─────────────────────┐
       │              │   SHOW LOGIN FORM   │
       │              └──────┬──────────────┘
       │                     │
       │                     │ 2. Enter Credentials
       │                     ▼
       │              ┌─────────────────────┐
       │              │   VALIDATE          │
       │              │   (auth.py)         │
       │              └──────┬──────────────┘
       │                     │
       │                     │ 3. Set Session
       │                     ▼
       │              ┌─────────────────────┐
       │              │  SESSION STATE      │
       │              │  authenticated=True │
       │              └──────┬──────────────┘
       │                     │
       └─── Authenticated ───┘
                             │
                             │ 4. Display Page
                             ▼
                  ┌─────────────────────┐
                  │   ADMIN PAGE        │
                  │   CONTENT           │
                  └─────────────────────┘
```

---

## Component Interaction Map

```
┌──────────────────────────────────────────────────────────────┐
│                        FRONTEND LAYER                        │
│                     (Streamlit Pages)                        │
└────────────┬─────────────────────────────────────┬───────────┘
             │                                     │
             │                                     │
┌────────────▼──────────┐              ┌──────────▼───────────┐
│   AUTHENTICATION      │              │   UI COMPONENTS      │
│       MODULE          │              │                      │
│                       │              │ - load_custom_css()  │
│ - require_auth()      │              │ - page_header()      │
│ - login()             │              │ - metric_card()      │
│ - logout()            │              │ - severity_badge()   │
│ - check_auth()        │              │ - footer()           │
└────────────┬──────────┘              └──────────────────────┘
             │
             │
┌────────────▼─────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                    │
└────────────┬─────────────────────────────────────┬───────────┘
             │                                     │
             │                                     │
┌────────────▼──────────┐              ┌──────────▼───────────┐
│   DATABASE MODULE     │              │   UTILITY MODULE     │
│                       │              │                      │
│ - init_database()     │              │ - save_image()       │
│ - save_detection()    │              │ - delete_image()     │
│ - get_all_detections()│              │ - format_timestamp() │
│ - save_citizen_report()│             │                      │
│ - update_status()     │              │ SEVERITY MODULE      │
│ - get_statistics()    │              │ - calculate_severity()│
└────────────┬──────────┘              └──────────────────────┘
             │
             │
┌────────────▼─────────────────────────────────────────────────┐
│                       DATA LAYER                             │
└────────────┬─────────────────────────────────────┬───────────┘
             │                                     │
             │                                     │
┌────────────▼──────────┐              ┌──────────▼───────────┐
│   SQLite DATABASE     │              │   FILE SYSTEM        │
│                       │              │                      │
│ - detections          │              │ - uploads/           │
│ - citizen_reports     │              │ - detected/          │
│ - repair_history      │              │                      │
└───────────────────────┘              └──────────────────────┘
```

---

## Access Control Matrix

```
┌─────────────────────┬──────────────┬──────────────┐
│      PAGE           │    PUBLIC    │    ADMIN     │
├─────────────────────┼──────────────┼──────────────┤
│ Home                │      ✅      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Image Detection     │      ✅      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Citizen Reporting   │      ✅      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Dashboard           │      ❌      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Detection History   │      ❌      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Map View            │      ❌      │      ✅      │
├─────────────────────┼──────────────┼──────────────┤
│ Citizen Reports     │      ❌      │      ✅      │
│ Admin               │              │              │
└─────────────────────┴──────────────┴──────────────┘
```

---

## Database Schema Relationships

```
┌─────────────────────────────────────────────────────────────┐
│                      detections                             │
├─────────────────────────────────────────────────────────────┤
│ id (PK)                                                     │
│ uploaded_image                                              │
│ detected_image                                              │
│ number_of_potholes                                          │
│ severity                                                    │
│ status                                                      │
│ latitude, longitude, address                                │
│ reported_by, notes                                          │
│ timestamp                                                   │
└────────────┬────────────────────────────────────────────────┘
             │
             │ 1:N relationship
             │
             ▼
┌─────────────────────────────────────────────────────────────┐
│                    repair_history                           │
├─────────────────────────────────────────────────────────────┤
│ id (PK)                                                     │
│ detection_id (FK) ──────────────────────────────────────────┤
│ old_status                                                  │
│ new_status                                                  │
│ updated_by                                                  │
│ notes                                                       │
│ timestamp                                                   │
└─────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────┐
│                   citizen_reports                           │
├─────────────────────────────────────────────────────────────┤
│ id (PK)                                                     │
│ reporter_name, reporter_email, reporter_phone               │
│ location_address                                            │
│ latitude, longitude                                         │
│ description                                                 │
│ image_path                                                  │
│ priority                                                    │
│ status                                                      │
│ timestamp                                                   │
└─────────────────────────────────────────────────────────────┘
```

---

## File Organization Structure

```
road_Damage/
│
├── 📄 app.py                          # Main entry point
├── 🔐 auth.py                         # Authentication module
├── 🗄️ database_enhanced.py            # Database operations
├── 🛠️ utils.py                        # Utility functions
├── 📊 severity.py                     # Severity calculation
├── 🗃️ pothole_detection.db           # SQLite database
│
├── 📁 pages/                          # Streamlit pages
│   ├── 2_Image Detection.py          # Public: AI detection
│   ├── 3_Detection History.py        # Admin: Manage detections
│   ├── 4_Dashboard.py                # Admin: Analytics
│   ├── 5_Map View.py                 # Admin: Geographic view
│   ├── 6_Citizen Reporting.py        # Public: Submit reports
│   └── 7_Citizen Reports Admin.py    # Admin: Review reports
│
├── 📁 components/                     # Reusable components
│   ├── ui_components.py              # UI elements
│   ├── charts.py                     # Chart generation
│   ├── map_components.py             # Map utilities
│   ├── notifications.py              # Notification system
│   └── report_generator.py           # Report generation
│
├── 📁 uploads/                        # Uploaded images
│   ├── uploaded_*.png                # AI detection uploads
│   └── citizen_report_*.png          # Citizen report images
│
├── 📁 detected/                       # AI-processed images
│   └── detected_*.png                # Annotated images
│
├── 📁 styles/                         # CSS styles
│
└── 📁 .claude/                        # Claude memory
    └── memory/
```

---

## Technology Stack

```
┌─────────────────────────────────────────────────────────────┐
│                      FRONTEND                               │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │Streamlit │  │  Folium  │  │ Plotly   │  │   HTML   │  │
│  │   UI     │  │   Maps   │  │  Charts  │  │   CSS    │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      BACKEND                                │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  Python  │  │ YOLOv8   │  │ OpenCV   │  │   PIL    │  │
│  │  Logic   │  │   AI     │  │  Image   │  │  Image   │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      DATABASE                               │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                 │
│  │  SQLite  │  │  Pandas  │  │   JSON   │                 │
│  │   DB     │  │   Data   │  │  Config  │                 │
│  └──────────┘  └──────────┘  └──────────┘                 │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      SECURITY                               │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                 │
│  │  SHA256  │  │ Session  │  │   RBAC   │                 │
│  │   Hash   │  │  State   │  │  Access  │                 │
│  └──────────┘  └──────────┘  └──────────┘                 │
└─────────────────────────────────────────────────────────────┘
```

---

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER DEVICES                             │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ Desktop  │  │  Laptop  │  │  Tablet  │  │  Mobile  │  │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘  │
└───────┼─────────────┼─────────────┼─────────────┼─────────┘
        │             │             │             │
        └─────────────┴─────────────┴─────────────┘
                      │
                      │ HTTP/HTTPS
                      ▼
        ┌─────────────────────────────┐
        │    WEB SERVER               │
        │    (Streamlit)              │
        │    Port: 8501               │
        └─────────────┬───────────────┘
                      │
        ┌─────────────┴───────────────┐
        │                             │
        ▼                             ▼
┌───────────────┐           ┌───────────────┐
│   DATABASE    │           │ FILE STORAGE  │
│   (SQLite)    │           │  (Local FS)   │
└───────────────┘           └───────────────┘
```

---

**This architecture provides:**
- ✅ Clear separation of concerns
- ✅ Scalable structure
- ✅ Secure access control
- ✅ Efficient data flow
- ✅ Easy maintenance
- ✅ Future extensibility
