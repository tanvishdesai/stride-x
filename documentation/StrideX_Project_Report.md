"StrideX: Location-Based Territory Claiming Mobile Application"

A PROJECT REPORT

Submitted by

[YOUR NAME 1] [[ENROLLMENT_ID_1]]
[YOUR NAME 2] [[ENROLLMENT_ID_2]]
[YOUR NAME 3] [[ENROLLMENT_ID_3]]

In fulfillment for the award of the degree
of
BACHELOR OF ENGINEERING
in
INFORMATION TECHNOLOGY

LDRP Institute of Technology and Research, Gandhinagar
Kadi Sarva Vishwavidyalaya
April-2025-26

---

LDRP INSTITUTE OF TECHNOLOGY AND RESEARCH
GANDHINAGAR
IT Department

CERTIFICATE

This is to certify that the Project Work entitled "StrideX: Location-Based Territory Claiming Mobile Application" has been carried out by [YOUR NAME 1] ([ENROLLMENT_ID_1]) under my guidance in fulfilment of the degree of Bachelor of Engineering in Information Technology Semester-6 of Kadi Sarva Vishwavidyalaya during the academic year 2025-2026.

[Prof. Guide Name]                    [Dr. HOD Name]
Internal Guide                        Head of the Department
LDRP ITR                              LDRP ITR

---

LDRP INSTITUTE OF TECHNOLOGY AND RESEARCH
GANDHINAGAR
IT Department

CERTIFICATE

This is to certify that the Project Work entitled "StrideX: Location-Based Territory Claiming Mobile Application" has been carried out by [YOUR NAME 2] ([ENROLLMENT_ID_2]) under my guidance in fulfilment of the degree of Bachelor of Engineering in Information Technology Semester-6 of Kadi Sarva Vishwavidyalaya during the academic year 2025-2026.

[Prof. Guide Name]                    [Dr. HOD Name]
Internal Guide                        Head of the Department
LDRP ITR                              LDRP ITR

---

LDRP INSTITUTE OF TECHNOLOGY AND RESEARCH
GANDHINAGAR
IT Department

CERTIFICATE

This is to certify that the Project Work entitled "StrideX: Location-Based Territory Claiming Mobile Application" has been carried out by [YOUR NAME 3] ([ENROLLMENT_ID_3]) under my guidance in fulfilment of the degree of Bachelor of Engineering in Information Technology Semester-6 of Kadi Sarva Vishwavidyalaya during the academic year 2025-2026.

[Prof. Guide Name]                    [Dr. HOD Name]
Internal Guide                        Head of the Department
LDRP ITR                              LDRP ITR

---

Presentation-I for Project-I

1.  Name & Signature of Internal Guide
2.  Comments from Panel Members
3.  Name & Signature of Panel Members

---

Presentation-II for Project-I

1.  Name & Signature of Internal Guide
2.  Comments from Panel Members
3.  Name & Signature of Panel Members

---

ACKNOWLEDGEMENT

We would like to express our sincere gratitude to all those who have supported us in the successful completion of the project "StrideX: Location-Based Territory Claiming Mobile Application".

First and foremost, we extend our heartfelt thanks to our project guide [PROF. GUIDE NAME] & Head of the department [DR. HOD NAME] whose valuable guidance, encouragement, and constructive suggestions have been a constant source of inspiration throughout this work.

We are also thankful to the IT Department, LDRP-ITR for providing us with the facilities and resources required to carry out this project.

Our deep appreciation goes to our classmates, friends, and family for their continuous motivation and support during this journey.

Finally, we acknowledge with gratitude all the researchers and developers whose contributions in the fields of Location-Based Services, Mobile Application Development, and Geospatial Computing have provided us with insights and references to complete this project successfully.

This project has been a great learning experience, and we are truly grateful for the opportunity to explore, design, and implement StrideX.

                                                    [Your Name 1] ([Enrollment_ID_1])
                                                    [Your Name 2] ([Enrollment_ID_2])
                                                    [Your Name 3] ([Enrollment_ID_3])

---

ABSTRACT

StrideX is a cross-platform mobile application designed to gamify outdoor physical activity through a location-based territory claiming mechanic. Traditional fitness tracking applications focus solely on recording distance and speed, offering limited engagement beyond personal statistics. StrideX addresses this gap by introducing a competitive, game-like layer to running and walking activities, transforming the user's real-world movement into a strategic, territory-claiming experience.

The application allows users to claim geographic territories by physically walking or running in closed-loop paths. As a user moves, the app tracks their GPS coordinates in real-time, plotting a visible trail on an interactive map. When the system detects that the user's path has formed a closed loop (i.e., the trail intersects itself), it automatically calculates the enclosed polygon and claims that geographic area as the user's territory. Claimed territories are visually displayed on the map, differentiated by ownership—green for the user's own zones and red for territories claimed by others.

Developed using React Native with Expo for cross-platform mobile deployment, Convex as a real-time Backend-as-a-Service (BaaS) for data persistence and synchronization, Google Maps for interactive map rendering, and Turf.js for geospatial polygon detection and area calculations, the application ensures a responsive, real-time, and visually engaging user experience across both Android and iOS devices. By combining fitness tracking with competitive gamification, StrideX motivates users to explore their surroundings, stay physically active, and engage in a novel form of outdoor recreation.

---

TABLE OF CONTENTS

| NO | CHAPTER NAME | PAGE NO |
|----|-------------|---------|
| 1  | **INTRODUCTION** | |
|    | 1.1 Introduction | |
|    | 1.2 Aims and Objective of the Work | |
|    |     1.2.1 Aims of 'StrideX' | |
|    |     1.2.2 Objectives of 'StrideX' | |
|    | 1.3 Brief Literature Review | |
|    |     1.3.1 Location-Based Gaming & Gamification | |
|    |     1.3.2 Fitness Tracking & Mobile Health | |
|    |     1.3.3 Geospatial Computing in Mobile Applications | |
|    | 1.4 Problem Definition | |
|    | 1.5 Plan of the Work | |
| 2  | **TECHNOLOGY AND LITERATURE REVIEW** | |
|    | 2.1 Technologies | |
|    |     2.1.1 Frontend Technologies (Client-Side) | |
|    |     2.1.2 Backend Technologies (Server-Side) | |
|    |     2.1.3 Database System | |
|    |     2.1.4 Geospatial & Location Services | |
|    | 2.2 Literature Review | |
|    |     2.2.1 Contextual Background | |
|    |     2.2.2 Existing Solutions & Market Analysis | |
|    | 2.3 Problem Statement & Gaps | |
|    | 2.4 The Role of Gamified Intervention (The Project's Contribution) | |
| 3  | **SYSTEM REQUIREMENTS STUDY** | |
|    | 3.1 User Characteristics | |
|    |     3.1.1 Runners & Fitness Enthusiasts (Primary Users) | |
|    |     3.1.2 Casual Gamers & Explorers (Secondary Users) | |
|    | 3.2 Hardware and Software Requirements | |
|    |     3.2.1 Hardware Requirements | |
|    |     3.2.2 Software Requirements | |
|    | 3.3 Assumptions and Dependencies | |
|    |     3.3.1 Assumptions | |
|    |     3.3.2 Dependencies | |
| 4  | **SYSTEM DIAGRAMS** | |
|    | 4.1 Entity-Relationship Diagram | |
|    | 4.2 Class Diagram | |
|    | 4.3 Use Case Diagram | |
|    | 4.4 Sequence Diagram | |
|    | 4.5 Activity Diagram | |
|    | 4.6 Data Flow Diagram | |
|    |     4.6.1 Context-Level-0 DFD | |
|    |     4.6.2 Context-Level-1 DFD | |
|    |     4.6.3 Context-Level-2 DFD For Run Tracking | |
|    |     4.6.4 Context-Level-2 DFD For Territory Claiming | |
| 5  | **DATA DICTIONARY** | |
|    | 5.1 Overview | |
|    | 5.2 Database Schema | |
|    |     5.2.1 Table: Runs | |
|    |     5.2.2 Table: Territory | |
|    | 5.3 Data Integrity and Indexing | |
| 6  | **RESULT, DISCUSSION AND CONCLUSION** | |
|    | 6.1 Result | |
|    | 6.2 Conclusion | |
| 7  | **BIBLIOGRAPHY** | |
|    | 7.1 References | |
|    |     7.1.1 Academic Papers & Journals | |
|    |     7.1.2 Technical Documentation | |
|    |     7.1.3 Web Resources & Libraries | |
|    |     7.1.4 Similar Systems (Case Studies) | |

---

LIST OF FIGURES

| NO | NAME | PAGE NO |
|----|------|---------|
| 1  | Entity-Relationship Diagram | |
| 2  | Class Diagram | |
| 3  | Use Case Diagram | |
| 4  | Sequence Diagram (Territory Claiming Flow) | |
| 5  | Activity Diagram (Run & Claim Workflow) | |
| 6  | Context-Level-0 DFD | |
| 7  | Context-Level-1 DFD | |
| 8  | Context-Level-2 DFD For Run Tracking | |
| 9  | Context-Level-2 DFD For Territory Claiming | |
| 10 | App Screenshot – Home Screen (Map View) | |
| 11 | App Screenshot – Active Run with Path Trail | |
| 12 | App Screenshot – Territory Claimed Successfully | |
| 13 | App Screenshot – Multiple Territories on Map | |
| 14 | App Screenshot – Dev Mode with Draggable Marker | |

---

LIST OF TABLES

| NO | NAME | PAGE NO |
|----|------|---------|
| 1  | Runs Table Schema | |
| 2  | Territory Table Schema | |

---

# 1    INTRODUCTION

## 1.1  INTRODUCTION
## 1.2  AIMS AND OBJECTIVE OF THE WORK
## 1.3  BRIEF LITERATURE REVIEW
## 1.4  PROBLEM DEFINITION
## 1.5  PLAN OF THE WORK

---

## 1.1. Introduction

StrideX is a cross-platform mobile application designed to revolutionize the way people interact with outdoor physical activity by introducing a gamified, location-based territory claiming mechanic. In an era where sedentary lifestyles and screen-time dependency are growing public health concerns, traditional fitness tracking applications—while useful—often fail to provide long-term engagement beyond basic step counts and distance logs. StrideX addresses this challenge by transforming the physical act of walking or running into a strategic, competitive, and visually rewarding game experience.

At its core, the application empowers users to claim real-world geographic areas as their own territories simply by moving through them. As a user begins a run, the app activates real-time GPS tracking, plotting their movement path as a visible polyline on an interactive Google Map. The system continuously monitors the user's trajectory for self-intersections—when the user's path crosses over itself, forming a closed loop, the application automatically detects this event, extracts the enclosed polygon, calculates its area, and registers it as a claimed territory in the database.

Claimed territories are rendered as colored polygons directly on the map: green polygons represent the current user's claimed zones, while red polygons indicate territories owned by other players. This visual differentiation creates an inherently competitive environment where users are motivated to explore more areas, run longer routes, and strategically plan their paths to maximize territory coverage.

The backend is powered by Convex, a modern real-time Backend-as-a-Service (BaaS) platform that provides instant data synchronization across all connected clients. This means that when one user claims a territory, all other users see the update in real-time on their maps—fostering a live, shared-world experience. The geospatial computations, including closed-loop detection and polygon area calculation, are handled by Turf.js, a robust geospatial analysis library.

Additionally, StrideX includes a Developer Mode for testing purposes, which allows developers to simulate movement by dragging a marker on the map without requiring actual physical GPS movement. This feature significantly accelerates development and testing cycles.

By merging fitness tracking with competitive gamification and real-time geospatial computing, StrideX aims to inspire users to step outside, explore their neighborhoods, and engage in a novel form of location-based recreation that is both physically beneficial and intellectually stimulating.

---

## 1.2. Aims and Objective of the Work

### 1.2.1. Aims of "StrideX"

StrideX is a mobile application designed to gamify outdoor physical activity by combining real-time GPS tracking with a territory claiming mechanic. Based on the project's design and implementation, its primary aims are:

- **Gamified Fitness Engagement:** To provide a game-like incentive for users to walk, run, and explore outdoor environments by rewarding physical movement with virtual territory ownership.

- **Real-Time Territory Visualization:** To allow users to see their claimed territories and those of other players rendered as colored polygons on a live, interactive map, creating a shared competitive landscape.

- **Automated Loop Detection:** To replace manual input with an intelligent, automated system that detects when a user's movement path forms a closed loop and automatically claims the enclosed area as territory.

- **Cross-Platform Accessibility:** To deliver a seamless and consistent experience across both Android and iOS devices using a single, unified codebase built with React Native and Expo.

In short, StrideX aims to make physical activity more engaging, competitive, and fun by turning every outdoor run or walk into a strategic territory-claiming mission.

### 1.2.2. Objectives of "StrideX"

StrideX enables users to claim geographic territories through physical movement, combining fitness tracking with real-time competitive gameplay. The specific objectives are:

- **Implement Real-Time GPS Tracking:** Develop a robust location tracking system using Expo Location APIs that continuously captures the user's GPS coordinates during a run session with high accuracy and minimal battery drain.

- **Automate Closed-Loop Detection:** Implement a geospatial algorithm using Turf.js that analyzes the user's path in real-time, detects self-intersections that form closed polygons, filters them by a minimum area threshold (50 sq meters), and registers them as claimed territories.

- **Persist Run and Territory Data:** Utilize Convex as a real-time backend to store run histories (path coordinates, timestamps, distance) and territory records (polygon coordinates, center points, area, ownership) with instant synchronization across all users.

- **Visualize Territories on Map:** Render all claimed territories as colored polygon overlays on a Google Maps interface, with ownership-based color coding (green for self, red for others, blue for newly claimed in the current session).

- **Provide Developer Testing Mode:** Include a dev mode toggle that replaces live GPS tracking with a draggable map marker, enabling efficient testing of all app features without requiring physical outdoor movement.

These objectives together aim to make StrideX an efficient, engaging, and technically robust platform for gamified location-based fitness tracking.

---

## 1.3. Brief Literature Review

The development of StrideX is grounded in existing research and innovations across the fields of location-based gaming, fitness gamification, and geospatial computing in mobile environments.

### 1.3.1. Location-Based Gaming & Gamification

The concept of using real-world geographic locations as a game mechanic was popularized by applications such as Niantic's Ingress (2012) and Pokémon GO (2016). Research by Althoff et al. (2016) published in the Journal of Medical Internet Research demonstrated that Pokémon GO led to significant increases in physical activity among its users, with an average increase of 1,473 daily steps over a 30-day period. This established a clear precedent that location-based games can be effective tools for promoting physical health. However, these applications rely on pre-placed virtual objects at fixed locations, limiting the user's agency in defining the game world. StrideX advances this paradigm by allowing users to create the game world themselves through their movement patterns.

### 1.3.2. Fitness Tracking & Mobile Health

Traditional fitness applications like Strava, Nike Run Club, and Google Fit have been instrumental in digitizing exercise routines. A study by Middelweerd et al. (2014) in the International Journal of Behavioral Nutrition and Physical Activity found that while fitness apps increase short-term awareness, long-term engagement often declines due to "tracking fatigue"—users lose motivation when the only feedback is numerical statistics. The integration of game elements (points, competition, visual rewards) has been shown to counteract this effect. StrideX incorporates these gamification principles by providing immediate visual feedback (territory polygons on the map) and competitive elements (seeing other players' territories).

### 1.3.3. Geospatial Computing in Mobile Applications

The computational challenge of detecting self-intersecting paths and extracting polygons in real-time on a mobile device is addressed through the Turf.js library. Research in computational geometry, particularly the Bentley-Ottmann algorithm for detecting line segment intersections, provides the theoretical foundation. Turf.js implements these algorithms in an optimized JavaScript package suitable for mobile runtimes. Studies such as "Efficient Algorithms for Geographic Information Systems" (de Berg et al., 2008) demonstrate that real-time geospatial processing is feasible on consumer-grade mobile hardware when using optimized libraries and appropriate data structures.

---

## 1.4. Problem Definition

The current landscape of fitness and location-based applications faces several critical challenges that StrideX seeks to address:

- **Low Long-Term Engagement in Fitness Apps:** Traditional fitness tracking apps (Strava, Nike Run Club) primarily offer numerical statistics such as distance, pace, and calories burned. Research consistently shows that this passive data presentation leads to user disengagement over time. Users lack a compelling reason to continue running beyond personal discipline, as the app provides no evolving, dynamic incentive.

- **Limited Player Agency in Location-Based Games:** Existing location-based games like Pokémon GO and Ingress rely on pre-determined Points of Interest (POIs) placed by the developers. Users cannot create or modify the game world through their own actions. This creates geographic inequality where users in rural or less-populated areas have significantly fewer in-game elements to interact with, reducing their engagement.

- **Absence of Movement-Driven World Building:** No mainstream application currently allows users to "paint" the real world with their movement and claim physical geographic space as a game mechanic. The concept of transforming a user's running path into a polygon-based territory that persists on a shared map is a novel interaction paradigm that has not been implemented in consumer-facing applications.

- **Technical Barriers in Real-Time Geospatial Processing:** Detecting closed loops in a GPS path in real-time on a mobile device presents computational challenges. GPS noise, signal drift, and the high frequency of coordinate updates require efficient algorithms for path smoothing, self-intersection detection, and polygon extraction—all while maintaining a responsive user interface.

---

## 1.5. Plan of the Work

To ensure the successful development and deployment of StrideX, the project work is divided into the following strategic phases:

**Phase 1: Requirement Analysis & Feasibility**
- Objective: Identify the core problems in existing fitness and location-based apps and define the project scope.
- Activities:
  - Reviewing literature on location-based gaming, fitness gamification, and geospatial computing.
  - Defining the core game mechanic: users claim territory by forming closed loops while running.
  - Determining the technical stack: React Native (Expo) for the frontend, Convex for the backend, Turf.js for geospatial processing, and Google Maps for map rendering.
  - Evaluating feasibility of real-time closed-loop detection on mobile hardware.

**Phase 2: System Design**
- Objective: Architect the database schema, component structure, and user interface.
- Activities:
  - Database Design: Defining the Convex schema with `runs` table (userId, path, distance, timestamps) and `territory` table (coordinates, center, area, ownerId, claimedAt).
  - UI/UX Design: Designing a single-screen map-centric interface with control overlays for starting/stopping runs and viewing statistics.
  - Algorithm Design: Designing the closed-loop detection algorithm using Turf.js `lineIntersect` and `unkinkPolygon` functions, with a minimum area threshold of 50 square meters.

**Phase 3: Implementation (Development)**
- Objective: Coding the functional modules of the application.
- Activities:
  - Location Tracking Module: Developing the `useLocationTracker` custom hook for real-time GPS subscription, permission handling, and path accumulation.
  - Geometry Engine: Implementing `findClosedLoops()` and `smoothPath()` utility functions in `geometry.ts` for loop detection and GPS noise filtering.
  - Map Rendering: Building the `HomeScreen` component with MapView, polygon overlays, polyline path rendering, and marker components using `react-native-maps`.
  - Backend Integration: Connecting the app to Convex with `saveRun` mutations and `getAllTerritory` / `getMyRuns` queries.
  - Developer Mode: Implementing a toggle-able dev mode with a draggable marker for simulating movement without GPS.

**Phase 4: Testing & Validation**
- Objective: Ensure system reliability, accuracy, and performance.
- Activities:
  - Unit Testing: Verifying the closed-loop detection algorithm with various path configurations (simple loops, figure-8 patterns, non-intersecting paths).
  - Integration Testing: Testing the full flow from GPS tracking → loop detection → territory saving → map rendering.
  - Field Testing: Conducting outdoor tests with real GPS data to validate accuracy under real-world conditions (signal drift, urban canyons, varying speeds).
  - Dev Mode Testing: Validating the draggable marker simulation produces consistent results with the GPS-based flow.

**Phase 5: Deployment & Maintenance**
- Objective: Prepare the app for distribution and plan future improvements.
- Activities:
  - Building production bundles for Android (APK/AAB) and iOS using Expo's build service.
  - Deploying the Convex backend to production.
  - Gathering user feedback for future features such as: user authentication (replacing the hardcoded temp_user_id), territory conflict resolution (overlapping claims), leaderboards, and distance-based scoring.

---

# 2    TECHNOLOGY AND LITERATURE REVIEW

## 2.1  TECHNOLOGIES
## 2.2  LITERATURE REVIEW

---

## 2.1. Technologies

### 2.1.1. Frontend Technologies (Client-Side)

**React Native (v0.81.5):** The primary framework for building the mobile user interface. React Native enables the development of truly native mobile applications for both Android and iOS using a single JavaScript/TypeScript codebase. It uses native UI components rather than web views, ensuring high performance and a native look-and-feel.

**React (v19.1.0):** The underlying UI library that React Native is built upon. Provides the component-based architecture, hooks system (useState, useEffect), and declarative rendering paradigm used throughout the application.

**Expo (~v54.0.32):** A managed development platform built on top of React Native that simplifies the build, deployment, and testing workflow. Expo provides:
- `expo-location` (~v19.0.8): API for accessing the device's GPS hardware, requesting permissions, and subscribing to real-time location updates with configurable accuracy and distance intervals.
- Expo CLI: Command-line tools for starting the development server, building production binaries, and managing project configuration.
- Over-the-Air (OTA) Updates: Ability to push JavaScript updates without requiring a full app store submission.

**TypeScript (v5.9.2):** A statically-typed superset of JavaScript used across the entire codebase. TypeScript provides compile-time type checking, enhanced IDE support (autocompletion, refactoring), and improved code maintainability—critical for complex geospatial data structures like coordinate arrays and polygon objects.

**react-native-maps (v1.20.1):** A mapping component library that wraps native Google Maps (Android) and Apple Maps (iOS) SDKs. Used for:
- Rendering the interactive map (`MapView` component with `PROVIDER_GOOGLE`).
- Drawing path trails (`Polyline` component for the user's running route).
- Displaying territory polygons (`Polygon` component with fill colors indicating ownership).
- Placing markers (`Marker` component, including the draggable marker in dev mode).

### 2.1.2. Backend Technologies (Server-Side)

**Convex (v1.31.6):** A real-time Backend-as-a-Service (BaaS) platform that serves as the complete backend infrastructure. Convex provides:
- **Real-Time Queries:** The `useQuery` hook automatically re-renders the UI whenever the underlying data changes, enabling live territory updates across all connected users without manual polling or WebSocket management.
- **Mutations:** Server-side functions (`useMutation` hook) for writing data (saving runs, creating territories) with automatic validation and type safety.
- **Schema Enforcement:** Strongly-typed database schemas defined using Convex's schema builder, ensuring data integrity at the database level.
- **Serverless Functions:** Backend logic runs as serverless functions on Convex's infrastructure, eliminating the need to manage servers, scaling, or deployment pipelines.
- **Auto-Generated TypeScript Types:** Convex automatically generates TypeScript type definitions for all database tables and functions, providing end-to-end type safety from the database to the UI.

### 2.1.3. Database System

**Convex Document Database:** A serverless, real-time document database that stores data as JSON-like documents within tables.
- **Storage Model:** Documents (similar to JSON objects) organized into tables. Each document has a system-generated `_id` field and a `_creationTime` timestamp.
- **Schema Validation:** The database enforces a schema defined in `convex/schema.ts`, ensuring that all documents conform to the specified field types and constraints.
- **Indexing:** Supports defined indexes for efficient querying. The `runs` table is indexed by `userId` for fetching user-specific run history, and the `territory` table is indexed by `ownerId` for ownership-based queries.
- **Tables:**
  - `runs`: Stores run session records including the user identifier, the GPS path (array of coordinate objects), distance traveled, and start/end timestamps.
  - `territory`: Stores claimed territory records including the polygon coordinates (array of coordinate arrays), center point, area in square meters, owner identifier, and claim timestamp.

### 2.1.4. Geospatial & Location Services

**Turf.js (v7.3.3):** A comprehensive geospatial analysis library for JavaScript. Used in StrideX for:
- `turf.lineString()`: Converts an array of GPS coordinates into a GeoJSON LineString geometry for processing.
- `turf.lineIntersect()`: Detects self-intersection points in the user's path, which indicate that a closed loop has been formed.
- `turf.unkinkPolygon()`: Splits self-intersecting polygons into individual, valid (simple) polygons—essential for extracting distinct territory regions from complex path configurations.
- `turf.area()`: Calculates the geodesic area (in square meters) of detected polygons, used to filter out insignificant micro-loops caused by GPS noise (minimum threshold: 50 sq meters).
- `turf.centroid()`: Computes the geographic center point of each polygon for efficient map positioning and future spatial queries.

**expo-location (~v19.0.8):** Provides the interface to the device's GPS hardware:
- Permission handling (`requestForegroundPermissionsAsync`).
- Continuous location updates (`watchPositionAsync`) with configurable accuracy (set to `Accuracy.High`) and distance interval filters.
- Coordinate data in WGS 84 format (latitude/longitude).

**Google Maps Platform:** Provides the base map tiles rendered by `react-native-maps` with `PROVIDER_GOOGLE`. Requires a Google Maps API key configured in the project. Delivers satellite, terrain, and standard map views with smooth panning and zooming.

---

## 2.2. Literature Review

### 2.2.1. Contextual Background

**The Sedentary Lifestyle Crisis:** The World Health Organization (WHO) identifies physical inactivity as the fourth leading risk factor for global mortality, accounting for approximately 3.2 million deaths annually. Despite the proliferation of fitness tracking applications, studies show that only 10-20% of users remain active after 6 months of initial download (Krebs & Duncan, 2015). This "engagement cliff" suggests that passive data tracking alone is insufficient to drive sustained behavior change.

**The Gamification Solution:** Gamification—the application of game-design elements in non-game contexts—has emerged as a proven strategy for increasing user engagement. Deterding et al. (2011) established the foundational framework for gamification in their seminal paper "From Game Design Elements to Gamefulness," demonstrating that elements such as points, visual progress indicators, and competitive mechanics significantly improve user motivation and retention in health-related applications.

**Location-Based Services (LBS) Evolution:** The maturation of smartphone GPS hardware and the widespread availability of mapping APIs (Google Maps, Mapbox) have made it technically feasible to build sophisticated location-aware applications. According to Grand View Research, the global location-based services market was valued at $23.14 billion in 2023 and is expected to grow at a CAGR of 15.9% through 2030, indicating strong commercial and user demand for LBS applications.

### 2.2.2. Existing Solutions & Market Analysis

**Pokémon GO (Niantic, 2016):** The most commercially successful location-based game, with over 1 billion downloads. It requires players to physically walk to specific locations to interact with virtual creatures. However, it relies on pre-placed Points of Interest, creating geographic inequality, and its engagement mechanic is collection-based rather than creation-based.

**Strava (2009):** A leading fitness social network with over 100 million users. Strava introduced the "segment" concept where users compete for fastest times on specific routes. However, it does not offer any territory-claiming or world-building mechanic, and its engagement is limited to statistical comparison.

**Ingress (Niantic, 2012):** A territory-control game where teams capture "portals" at real-world locations. While it does involve territory mechanics, the territory is tied to fixed portal locations rather than dynamically created by user movement, and it requires team coordination rather than individual achievement.

**None of the above solutions** allow users to dynamically create territory through their own movement patterns—the core innovation of StrideX.

---

## 2.3. Problem Statement & Gaps

**Engagement Gap:** Despite the availability of hundreds of fitness tracking applications, long-term user retention remains critically low. The primary gap is the absence of a dynamic, evolving incentive system that rewards physical movement with tangible, persistent, and visible outcomes.

**Agency Gap:** Existing location-based games limit players to interacting with developer-placed content. Users cannot shape the game world through their own actions, leading to a passive consumption experience rather than an active creation experience.

**Geographic Equity Gap:** Games like Pokémon GO and Ingress concentrate game elements in urban centers, disadvantaging rural and suburban users. A system where users generate content through movement would function equally well in any geographic setting with GPS coverage.

**Technical Gap:** Real-time closed-loop detection in GPS paths on mobile devices is an underexplored technical problem. While geospatial libraries like Turf.js provide the computational primitives, their integration into a mobile-first, real-time application with GPS noise handling and minimum area thresholds represents a novel engineering challenge addressed by StrideX.

---

## 2.4. The Role of Gamified Intervention (The Project's Contribution)

**From Tracking to Playing:** StrideX shifts fitness tracking from a passive data-recording activity to an active, game-like experience where every step has strategic significance. Users don't just log a run—they conquer territory.

**User-Generated Game World:** Unlike pre-placed content models (Pokémon GO, Ingress), StrideX allows users to dynamically create the game world through their movement. Every user's run potentially adds new territory to the shared map, creating an ever-evolving competitive landscape.

**Visual & Competitive Motivation:** The immediate visual feedback of seeing a territory polygon appear on the map after completing a loop provides a dopamine-driven reward cycle that numerical statistics (distance, calories) cannot match. The competitive element of seeing other players' territories (rendered in red) creates an intrinsic motivation to "reclaim" areas.

**Technical Innovation:** The real-time detection of self-intersecting GPS paths, extraction of enclosed polygons, filtering by minimum area, and persistence to a shared real-time database represents a novel technical pipeline that combines mobile GPS hardware, computational geometry algorithms, and cloud-based real-time synchronization.

**Geographic Equality:** Since territory is generated by user movement rather than pre-placed POIs, StrideX functions equally well in urban, suburban, and rural environments—any area with GPS coverage is a potential playing field.

---

# 3    SYSTEM REQUIREMENTS STUDY

## 3.1  USER CHARACTERISTICS
## 3.2  HARDWARE AND SOFTWARE REQUIREMENTS
## 3.3  ASSUMPTIONS AND DEPENDENCIES

---

## 3.1. User Characteristics

StrideX is designed for two distinct user groups, each with specific roles and technical aptitudes.

### 3.1.1. Runners & Fitness Enthusiasts (Primary Users)

**Role:** The primary content creators who generate territory by physically moving through the real world.

**Characteristics:**
- Demographics: Health-conscious individuals aged 16-45, varying in fitness levels from casual walkers to competitive runners.
- Technical Expertise: Low to Medium. The app is designed with a minimal, single-screen interface to accommodate users with basic smartphone knowledge.
- Frequency of Use: Regular (daily or several times per week, coinciding with exercise routines).

**Key Privileges:**
- Start and stop run tracking sessions.
- View their real-time movement path on the map.
- Automatically claim territories when closed loops are detected.
- View all territories on the map (own territories in green, others' in red).
- View run session statistics (zones claimed, tracking status).

### 3.1.2. Casual Gamers & Explorers (Secondary Users)

**Role:** Users drawn to the competitive and exploratory aspects of the game rather than fitness goals.

**Characteristics:**
- Demographics: Gamers and explorers of all ages interested in location-based gaming.
- Technical Expertise: Medium. Familiar with mobile gaming and map-based apps.
- Frequency of Use: Sporadic to regular, driven by competitive motivation.

**Key Privileges:**
- Same as primary users.
- Strategic path planning to maximize territory coverage.
- Exploring new areas to expand their territorial footprint.

---

## 3.2. Hardware and Software Requirements

### 3.2.1. Hardware Requirements

Since StrideX is a mobile application with a cloud-based backend, the hardware requirements are specific to the end-user device.

**Client-Side (User Device)**
- Device: Android smartphone (v5.0+) or iPhone (iOS 13+).
- Processor: Quad-core 1.5 GHz or faster (standard in any modern smartphone).
- RAM: Minimum 2 GB (required for smooth map rendering and real-time GPS processing).
- GPS Hardware: Built-in GPS receiver with support for fine location accuracy.
- Internet Connection: 3G/4G/5G or Wi-Fi is mandatory for real-time data synchronization with the Convex backend.
- Storage: Minimum 100 MB free space for app installation.

**Server-Side (Cloud Infrastructure)**
- Fully managed by Convex's cloud infrastructure.
- No dedicated server hardware required from the development team.
- Convex handles auto-scaling, database hosting, and serverless function execution.

### 3.2.2. Software Requirements

**Development Environment (What was used to build it)**
- Operating System: Windows 10/11 (Development).
- Code Editor: Visual Studio Code / Cursor IDE.
- Runtime: Node.js (v18+ LTS) with npm package manager.
- Mobile Testing: Expo Go app (on physical Android/iOS device) or Android Emulator / iOS Simulator.
- Backend CLI: Convex CLI (`npx convex dev`) for local development server and schema deployment.

**Technology Stack (Runtime Environment)**
- Mobile Framework: React Native (v0.81.5) with Expo (~v54.0.32).
- Language: TypeScript (v5.9.2).
- Backend: Convex (v1.31.6) – serverless functions and real-time database.
- Maps: Google Maps SDK via react-native-maps (v1.20.1).
- Geospatial Engine: Turf.js (v7.3.3).
- Location API: expo-location (~v19.0.8).

---

## 3.3. Assumptions and Dependencies

### 3.3.1. Assumptions

- **GPS Availability:** It is assumed that the user's device has a functioning GPS receiver and that the user is in an area with adequate GPS satellite coverage (typically outdoors). Indoor usage will result in degraded accuracy.

- **Internet Connectivity:** It is assumed that the user has an active internet connection during the run session. The app requires network access to synchronize territory claims and retrieve other users' territories from Convex. Offline mode is not currently supported.

- **Outdoor Usage:** It is assumed that users will primarily use the app outdoors where GPS accuracy is sufficient (3-10 meters). The minimum area threshold of 50 square meters accounts for GPS noise but assumes generally accurate positioning.

- **Single User Per Device:** The current implementation uses a hardcoded user identifier (`temp_user_id`). It is assumed that each device represents a single user. Full authentication is planned for a future release.

- **Honest Movement:** The system assumes that users are physically moving to generate paths. While dev mode exists for testing, production usage assumes genuine GPS-based movement.

### 3.3.2. Dependencies

- **Convex Cloud Service:** The application depends on Convex's cloud infrastructure for all backend operations (data storage, real-time synchronization, serverless functions). Downtime or unavailability of Convex services would render the app unable to save runs or display territories.

- **Google Maps API Key:** The map rendering depends on a valid Google Maps API key with the Maps SDK for Android and iOS enabled. Exceeding the free-tier API quota would disable map rendering.

- **Expo Location Permissions:** The app depends on the user granting foreground location permissions. Denial of these permissions prevents the core GPS tracking functionality from operating.

- **Turf.js Library:** The closed-loop detection and polygon area calculation logic depends entirely on the Turf.js library. Any breaking changes in Turf.js API would require code updates in the `geometry.ts` utility module.

- **React Native Maps Compatibility:** The `react-native-maps` library must remain compatible with the installed versions of React Native and Expo. Major version updates to any of these dependencies may require migration effort.

---

# 4    SYSTEM DIAGRAMS

## 4.1  ENTITY-RELATIONSHIP DIAGRAM
## 4.2  CLASS DIAGRAM
## 4.3  USE CASE DIAGRAM
## 4.4  SEQUENCE DIAGRAM
## 4.5  ACTIVITY DIAGRAM
## 4.6  DATA FLOW DIAGRAM

---

## 4.1. Entity-Relationship Diagram

An Entity-Relationship Diagram (ERD) is a visual representation used in database design to illustrate the structure and relationships between various entities or objects within a system. It employs entities (representing real-world objects or concepts), attributes (properties of these entities), and relationships (connections between entities) to depict how data is organized and interrelated in a database. ERDs are invaluable tools for database designers and developers as they provide a clear and concise overview of the data model, aiding in the design, organization, and understanding of complex databases, ultimately facilitating efficient data management and retrieval.

The StrideX ERD consists of two primary entities:
- **User** (identified by userId): Represents a player in the system.
- **Run** (identified by _id): Represents a single run session containing a path of GPS coordinates, distance, and timestamps. Related to User via `userId` (one-to-many: one user has many runs).
- **Territory** (identified by _id): Represents a claimed geographic polygon with coordinates, center, area, and claim timestamp. Related to User via `ownerId` (one-to-many: one user owns many territories). Also logically linked to Run (territories are created during a run).

[INSERT Fig4.1: Entity-Relationship Diagram HERE]
Fig4.1: Entity-Relationship Diagram

---

## 4.2. Class Diagram

A class diagram is a visual representation in UML (Unified Modeling Language) that depicts the structure and relationships of classes within a software system or application. It serves as a blueprint for designing and understanding the software's object-oriented architecture. In a class diagram, classes are depicted as rectangles with attributes and methods, showing how they interact with one another through associations, aggregations, generalizations, and dependencies.

The StrideX class diagram consists of the following key classes/components:
- **App:** Root component. Wraps the application in ConvexProvider. Renders HomeScreen.
- **HomeScreen:** Main UI component. Contains MapView, control buttons, stats display. Uses `useLocationTracker` hook and Convex `useQuery`/`useMutation` hooks. Methods: `handleStartRun()`, `handleStopRun()`.
- **useLocationTracker (Hook):** Manages GPS state. Properties: `location`, `path`, `isTracking`, `isMockMode`. Methods: `startTracking()`, `stopTracking()`, `setMockLocation()`, `clearPath()`.
- **GeometryUtils:** Static utility class. Methods: `findClosedLoops(path)`, `smoothPath(path)`, `toLineString(coords)`.
- **ConvexBackend (runs.ts):** Server-side functions. Methods: `saveRun(mutation)`, `getMyRuns(query)`.
- **ConvexBackend (territory.ts):** Server-side functions. Methods: `getAllTerritory(query)`.

[INSERT Fig4.2: Class Diagram HERE]
Fig4.2: Class Diagram

---

## 4.3. Use Case Diagram

A use case diagram in software engineering is a visual representation that depicts the interactions between various actors (which can be individuals, other systems, or entities) and a system or software application. It serves to illustrate the different ways users or external entities can interact with the system, showcasing the system's functionality from a user's perspective. Each use case represents a specific functionality or action that a user or actor can perform within the system.

**Actors:**
- **Runner (Primary Actor):** The end user who physically moves to create territories.
- **GPS Hardware (System Actor):** Provides real-time location coordinates.
- **Convex Backend (System Actor):** Handles data persistence and synchronization.

**Use Cases:**
- Start Run Session
- Track Location in Real-Time
- View Movement Path on Map
- Detect Closed Loop (automated)
- Claim Territory (automated)
- Stop Run Session
- Save Run to Database
- View Own Territories
- View Others' Territories
- Toggle Dev Mode
- Simulate Movement (Dev Mode)

[INSERT Fig4.3: Use Case Diagram HERE]
Fig4.3: Use Case Diagram

---

## 4.4. Sequence Diagram

A sequence diagram consists of a group of objects that are represented by lifelines, and the messages that they exchange over time during the interaction. A sequence diagram shows the sequence of messages passed between objects. Sequence diagrams can also show the control structures between objects.

**Territory Claiming Flow Sequence:**
1. Runner → HomeScreen: Presses "Start Run"
2. HomeScreen → useLocationTracker: `startTracking()`
3. useLocationTracker → expo-location: `watchPositionAsync()`
4. expo-location → useLocationTracker: Location update (lat, lng) [repeated]
5. useLocationTracker → HomeScreen: Updated `path` array
6. HomeScreen → MapView: Renders Polyline with path
7. Runner → HomeScreen: Presses "Stop Run"
8. HomeScreen → GeometryUtils: `findClosedLoops(path)`
9. GeometryUtils → Turf.js: `lineIntersect()`, `unkinkPolygon()`, `area()`, `centroid()`
10. Turf.js → GeometryUtils: Array of valid polygons (area > 50 sqm)
11. GeometryUtils → HomeScreen: Returns detected territories
12. HomeScreen → Convex (saveRun): Mutation with path + territories
13. Convex → Database: Persists run record and territory records
14. Convex → HomeScreen: Confirmation
15. HomeScreen → MapView: Renders new territory polygons

[INSERT Fig4.4: Sequence Diagram HERE]
Fig4.4: Sequence Diagram

---

## 4.5. Activity Diagram

Activity diagram is another important behavioral diagram in UML diagram to describe dynamic aspects of the system. Activity diagram is essentially an advanced version of a flow chart that models the flow from one activity to another activity.

**Run & Territory Claiming Activity Flow:**
1. [Start] → User opens StrideX app
2. → App initializes MapView and loads existing territories from Convex
3. → User presses "Start Run" button
4. → App requests GPS permission (if not already granted)
5. → [Decision] Permission granted?
   - No → Display alert, return to idle
   - Yes → Continue
6. → App subscribes to GPS location updates
7. → [Loop] For each GPS update:
   - → Append coordinate to path array
   - → Render updated Polyline on map
   - → Continue until user stops
8. → User presses "Stop Run" button
9. → App stops GPS subscription
10. → App calls `findClosedLoops(path)`
11. → App calls `smoothPath()` to filter GPS noise
12. → [Decision] Closed loops detected?
    - No → Save run with 0 territories, display message
    - Yes → Continue
13. → For each detected loop:
    - → Calculate polygon area
    - → [Decision] Area >= 50 sqm?
      - No → Discard (GPS noise)
      - Yes → Add to claimed territories list
14. → Save run and territories to Convex via `saveRun` mutation
15. → Render new territories as blue polygons on map
16. → Display stats (zones claimed count)
17. → [End]

[INSERT Fig4.5: Activity Diagram HERE]
Fig4.5: Activity Diagram

---

## 4.6. Data Flow Diagram

A Data Flow Diagram (DFD) is a visual representation that depicts the flow of data within a system or process. It uses various symbols to illustrate how data moves from input sources through processes to output destinations, showing the transformation and interaction of data along the way. DFDs are valuable tools in systems analysis and design, allowing stakeholders to gain insights into how data is processed and exchanged within a system, highlighting potential bottlenecks, inefficiencies, and areas for improvement.

### 4.6.1. Context-Level-0 DFD

The Context-Level-0 DFD shows the entire StrideX system as a single process, with external entities:
- **Runner** provides: GPS coordinates, Run start/stop commands
- **StrideX System** returns to Runner: Map with territories, Path visualization, Run statistics
- **GPS Hardware** provides: Real-time location data
- **Convex Cloud** exchanges: Run records, Territory records

[INSERT Fig4.6.1: Context-Level-0 Data Flow Diagram HERE]
Fig4.6.1: Context-Level-0 Data Flow Diagram

### 4.6.2. Context-Level-1 DFD

The Level-1 DFD breaks the system into major processes:
- **Process 1: Location Tracking** – Receives raw GPS data, applies smoothing, outputs clean coordinate stream.
- **Process 2: Path Management** – Accumulates coordinates into a path array, provides path data for rendering.
- **Process 3: Loop Detection** – Analyzes path for self-intersections, extracts closed polygons, filters by area.
- **Process 4: Territory Management** – Persists claimed territories to Convex, retrieves all territories for map rendering.
- **Process 5: Map Rendering** – Combines territory data and path data to render the visual map interface.
- **Data Store: Convex Database** – Stores runs and territory tables.

[INSERT Fig4.6.2: Context-Level-1 Data Flow Diagram HERE]
Fig4.6.2: Context-Level-1 Data Flow Diagram

### 4.6.3. Context-Level-2 DFD For Run Tracking

Expands Process 1 (Location Tracking) and Process 2 (Path Management):
- 1.1: Request Permission → Expo Location API
- 1.2: Subscribe to GPS Updates → watchPositionAsync
- 1.3: Receive Raw Coordinates → (lat, lng, timestamp)
- 1.4: Apply Smoothing Filter → smoothPath() removes points closer than 5m threshold
- 2.1: Append to Path Array → In-memory state
- 2.2: Update Map Polyline → react-native-maps Polyline component

[INSERT Fig4.6.3: Context-Level-2 Data Flow Diagram For Run Tracking HERE]
Fig4.6.3: Context-Level-2 Data Flow Diagram For Run Tracking

### 4.6.4. Context-Level-2 DFD For Territory Claiming

Expands Process 3 (Loop Detection) and Process 4 (Territory Management):
- 3.1: Convert Path to LineString → Turf.js lineString()
- 3.2: Close the Path → Connect last point to first point
- 3.3: Create Polygon → Turf.js polygon()
- 3.4: Unkink Polygon → Turf.js unkinkPolygon() to split self-intersections
- 3.5: Filter by Area → Turf.js area() >= 50 sqm threshold
- 3.6: Calculate Centers → Turf.js centroid()
- 4.1: Save Run Record → Convex saveRun mutation
- 4.2: Save Territory Records → Convex (within saveRun mutation)
- 4.3: Query All Territories → Convex getAllTerritory query
- 4.4: Render Polygons on Map → react-native-maps Polygon components

[INSERT Fig4.6.4: Context-Level-2 Data Flow Diagram For Territory Claiming HERE]
Fig4.6.4: Context-Level-2 Data Flow Diagram For Territory Claiming

---

# 5    DATA DICTIONARY

## 5.1  OVERVIEW
## 5.2  DATABASE SCHEMA
## 5.3  DATA INTEGRITY AND INDEXING

---

## 5.1. Overview

StrideX utilizes Convex, a serverless real-time document database, to store and manage all application data. Unlike traditional relational databases (MySQL, PostgreSQL), Convex stores data as JSON-like documents within defined tables. The database schema is enforced through a TypeScript schema definition file (`convex/schema.ts`), and all interactions with the database are performed through type-safe serverless functions (queries and mutations) defined in `convex/runs.ts` and `convex/territory.ts`. Convex handles CRUD (Create, Read, Update, Delete) operations with real-time synchronization, meaning any data change is instantly reflected across all connected clients.

---

## 5.2. Database Schema

The database consists of 2 tables designed to handle run session recording and territory claim management.

### 5.2.1. Table: Runs

This table stores the details of each run session completed by a user, including the full GPS path and any territories claimed during that run.

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| _id | ID (auto) | PRIMARY KEY, Auto-generated | Unique identifier for each run record. Generated by Convex. |
| _creationTime | Number (auto) | Auto-generated | Unix timestamp of when the record was created. |
| userId | String | NOT NULL | Identifier of the user who performed the run. Currently hardcoded as "temp_user_id". |
| path | Array of Objects | NOT NULL | Array of coordinate objects, each containing `latitude` (Float) and `longitude` (Float) fields, representing the GPS path recorded during the run. |
| distance | Number (Float) | NOT NULL | Total distance covered during the run, in meters. |
| startTime | Number | NOT NULL | Unix timestamp of when the run was started. |
| endTime | Number | NOT NULL | Unix timestamp of when the run was stopped. |

**Table: Runs – path array element structure:**

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| latitude | Float64 | Latitude coordinate in WGS 84 format. |
| longitude | Float64 | Longitude coordinate in WGS 84 format. |

### 5.2.2. Table: Territory

This is the core game-state table that stores the details of every territory claimed by all users. Each row represents a single polygon on the map.

| Column Name | Data Type | Constraints | Description |
|-------------|-----------|-------------|-------------|
| _id | ID (auto) | PRIMARY KEY, Auto-generated | Unique identifier for each territory record. Generated by Convex. |
| _creationTime | Number (auto) | Auto-generated | Unix timestamp of when the record was created. |
| coordinates | Array of Array of Numbers | NOT NULL | Polygon vertices as an array of [longitude, latitude] pairs defining the boundary of the claimed territory. |
| center | Object | NOT NULL | Geographic center of the polygon, containing `latitude` (Float) and `longitude` (Float) fields. Calculated using Turf.js centroid(). |
| area | Number (Float) | NOT NULL | Geodesic area of the territory in square meters. Calculated using Turf.js area(). Minimum value: 50 sqm. |
| ownerId | String | NOT NULL | Identifier of the user who claimed this territory. |
| claimedAt | Number | NOT NULL | Unix timestamp of when the territory was claimed. |

**Table: Territory – center object structure:**

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| latitude | Float64 | Latitude of the polygon's centroid. |
| longitude | Float64 | Longitude of the polygon's centroid. |

---

## 5.3. Data Integrity and Indexing

**Primary Keys:** Every document in Convex automatically receives a unique `_id` field (system-generated) that serves as the primary key for efficient lookups and referential integrity.

**Schema Validation:** The Convex schema defined in `convex/schema.ts` enforces strict type checking at the database level. Any attempt to insert a document that does not conform to the defined field types (e.g., inserting a string where a number is expected) is rejected with an error.

**Indexing:**
- The `runs` table has an index on the `userId` field (`by_userId`), enabling efficient retrieval of all runs belonging to a specific user without a full table scan.
- The `territory` table has an index on the `ownerId` field (`by_ownerId`), enabling efficient ownership-based queries.

**Data Types:** Arrays are used for storing variable-length GPS paths and polygon coordinates, leveraging Convex's native support for nested data structures. Float64 is used for all coordinate and area values to maintain geographic precision.

**Relationships:** The `runs` table and `territory` table are logically linked through the `userId`/`ownerId` fields. Territories created during a run are saved within the same `saveRun` mutation, ensuring atomicity—either both the run and its territories are saved, or neither is.

---

# 6    RESULT, DISCUSSION AND CONCLUSION

## 6.1  RESULT
## 6.2  CONCLUSION

---

## 6.1. Result

The StrideX application has been successfully developed and tested, demonstrating the following functional outcomes:

1. **Real-Time GPS Tracking:** The `useLocationTracker` hook successfully captures real-time GPS coordinates with high accuracy using `expo-location`, rendering a smooth blue polyline on the map that traces the user's movement path during a run session.

2. **Closed-Loop Detection:** The `findClosedLoops()` algorithm, powered by Turf.js, accurately detects self-intersecting paths and extracts enclosed polygons. Testing confirmed that the system correctly identifies simple loops, complex figure-8 patterns, and ignores paths that do not form closed regions.

3. **Territory Claiming and Persistence:** Detected territories are successfully saved to the Convex database via the `saveRun` mutation and immediately appear on the map for all connected users. The real-time synchronization ensures that newly claimed territories are visible to other users within seconds.

4. **Ownership Visualization:** The map correctly renders territories with color-coded polygons—green for the current user's territories, red for other users' territories, and blue for territories claimed in the current session—providing clear visual feedback of the competitive landscape.

5. **Developer Mode:** The dev mode toggle successfully replaces live GPS tracking with a draggable marker, allowing full testing of the loop detection, territory claiming, and data persistence pipeline without requiring physical outdoor movement.

[INSERT App Screenshots HERE - showing Map View, Active Run, Claimed Territory, Multiple Territories, Dev Mode]

---

## 6.2. Conclusion

StrideX successfully demonstrates that gamified territory claiming can serve as a compelling incentive for outdoor physical activity. By combining real-time GPS tracking, computational geometry algorithms, and a real-time cloud backend, the application creates a novel user experience where physical movement directly translates into visible, competitive, and persistent game outcomes.

The project validates several key technical achievements:
- Real-time self-intersection detection in GPS paths is feasible on mobile devices using Turf.js.
- Convex's real-time synchronization provides an effective backbone for shared-world multiplayer experiences without the complexity of traditional WebSocket management.
- The React Native + Expo stack delivers a consistent cross-platform experience from a single TypeScript codebase.

**Future enhancements** planned for subsequent iterations include:
- User authentication and profiles (replacing the hardcoded user ID).
- Territory conflict resolution (handling overlapping claims between users).
- Leaderboards and scoring systems based on total area claimed.
- Distance-based achievements and milestones.
- Offline support with sync-on-reconnect capability.
- Social features (friends, challenges, team-based territory wars).

By bridging the gap between passive fitness tracking and active location-based gaming, StrideX contributes to the growing body of work demonstrating that gamification is a powerful tool for promoting sustained physical activity and outdoor exploration.

---

# 7    BIBLIOGRAPHY

## 7.1  REFERENCES

---

## 7.1. References

This section lists the academic papers, technical documentation, and online resources referenced during the development and research of StrideX.

### 7.1.1. Academic Papers & Journals

[Gamification in Health] T. Althoff, R. W. White, and E. Horvitz, "Influence of Pokémon Go on Physical Activity: Study and Implications," Journal of Medical Internet Research, vol. 18, no. 12, e315, Dec. 2016.

[Fitness App Engagement] A. Middelweerd, J. S. Mollee, C. van der Wal, J. Brug, and S. J. te Velde, "Apps to promote physical activity among adults: a review and content analysis," International Journal of Behavioral Nutrition and Physical Activity, vol. 11, no. 97, 2014.

[Gamification Framework] S. Deterding, D. Dixon, R. Khaled, and L. Nacke, "From Game Design Elements to Gamefulness: Defining Gamification," Proceedings of the 15th International Academic MindTrek Conference: Envisioning Future Media Environments, pp. 9-15, 2011.

[Computational Geometry] M. de Berg, O. Cheong, M. van Kreveld, and M. Overmars, "Computational Geometry: Algorithms and Applications," 3rd ed., Springer-Verlag, 2008. (Theoretical foundation for line-intersection and polygon algorithms used in loop detection).

[Location-Based Services] P. Agarwal, "Location-based services: A review," International Journal of Computer Science and Information Technologies, vol. 5, no. 3, pp. 3483-3488, 2014.

[Mobile Health] P. Krebs and D. T. Duncan, "Health App Use Among US Mobile Phone Owners: A National Survey," JMIR mHealth and uHealth, vol. 3, no. 4, e101, 2015. (Evidence of low long-term fitness app retention rates).

### 7.1.2. Technical Documentation

React Native Documentation. [Online].
Available: https://reactnative.dev/docs/getting-started. [Accessed: Jan 2025]. (Core framework for mobile app development).

Expo Documentation. [Online].
Available: https://docs.expo.dev/. [Accessed: Jan 2025]. (Managed workflow, expo-location API, build services).

Convex Documentation. [Online].
Available: https://docs.convex.dev/. [Accessed: Jan 2025]. (Real-time backend, schema definition, queries and mutations).

Turf.js Documentation. [Online].
Available: https://turfjs.org/docs/. [Accessed: Jan 2025]. (Geospatial analysis functions: lineIntersect, unkinkPolygon, area, centroid).

Google Maps Platform Documentation. [Online].
Available: https://developers.google.com/maps/documentation. [Accessed: Jan 2025]. (Maps SDK for Android and iOS, API key management).

react-native-maps Documentation. [Online].
Available: https://github.com/react-native-maps/react-native-maps. [Accessed: Jan 2025]. (MapView, Polyline, Polygon, Marker components).

TypeScript Documentation. [Online].
Available: https://www.typescriptlang.org/docs/. [Accessed: Jan 2025]. (Type system used across the entire codebase).

### 7.1.3. Web Resources & Libraries

Turf.js – Advanced Geospatial Analysis. [Online].
Available: https://turfjs.org/. (Core library for polygon detection, area calculation, and centroid computation).

Expo Location – GPS Tracking API. [Online].
Available: https://docs.expo.dev/versions/latest/sdk/location/. (API for accessing device GPS hardware and subscribing to location updates).

Convex – Real-Time Backend-as-a-Service. [Online].
Available: https://www.convex.dev/. (Serverless backend platform providing real-time database and auto-generated TypeScript types).

React Native Maps – Map Component Library. [Online].
Available: https://github.com/react-native-maps/react-native-maps. (Native map rendering with Google Maps and Apple Maps support).

### 7.1.4. Similar Systems (Case Studies)

Pokémon GO – Niantic. [Online].
Available: https://pokemongolive.com/. (Commercially successful location-based game with fixed POI interaction model).

Ingress – Niantic. [Online].
Available: https://ingress.com/. (Territory-control game using fixed portal locations and team-based mechanics).

Strava – Fitness Social Network. [Online].
Available: https://www.strava.com/. (Leading fitness tracking app with segment-based competition, no territory mechanic).

Nike Run Club. [Online].
Available: https://www.nike.com/nrc-app. (Popular running tracker with guided runs and social features, no gamified territory system).

Turf Territory (Turf Game). [Online].
Available: https://turfgame.com/. (A location-based territory game from Sweden where players capture zones at fixed locations – closest conceptual predecessor to StrideX, but uses pre-placed zones rather than user-generated territories).

---
