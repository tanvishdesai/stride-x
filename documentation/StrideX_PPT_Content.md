# StrideX – Project Presentation (7-8 Slides)

---

## Slide 1: Title Slide

**Title:** StrideX: Location-Based Territory Claiming Mobile Application

**Subtitle:** A Gamified Fitness Tracking App Using Real-Time GPS & Geospatial Computing

**Presented by:**
- [Your Name 1] ([Enrollment_ID_1])
- [Your Name 2] ([Enrollment_ID_2])
- [Your Name 3] ([Enrollment_ID_3])

**Guide:** [Prof. Guide Name]
**Department:** Information Technology, LDRP ITR, Gandhinagar
**Academic Year:** 2025-26

---

## Slide 2: Introduction & Problem Statement

**What is StrideX?**
- A cross-platform mobile app that turns running/walking into a territory-claiming game
- Users walk in closed-loop paths → the enclosed area becomes their territory on a shared map
- Green = your territory, Red = others' territory → creates a live competitive landscape

**Problems We Solve:**

| Problem | Current Apps | StrideX Solution |
|---------|-------------|-----------------|
| Low long-term engagement | Strava, Nike Run Club show only numbers (distance, pace) | Visual territory rewards on a live map |
| No player agency | Pokémon GO uses fixed, pre-placed locations | Users CREATE the game world by moving |
| Geographic inequality | Rural users have fewer POIs in location-based games | Works anywhere GPS exists |
| No movement-driven world building | No app lets you "paint" the real world with your movement | Closed-loop paths become persistent polygon territories |

---

## Slide 3: Technology Stack

**Frontend (Mobile App):**
- **React Native** (v0.81.5) + **Expo** (~v54.0.32) → Cross-platform (Android + iOS) from a single TypeScript codebase
- **react-native-maps** (v1.20.1) → Google Maps rendering with Polylines, Polygons, Markers
- **TypeScript** (v5.9.2) → End-to-end type safety

**Backend (Cloud):**
- **Convex** (v1.31.6) → Real-time Backend-as-a-Service
  - Serverless functions (no server management)
  - Real-time data sync (territory updates appear instantly for all users)
  - Auto-generated TypeScript types

**Geospatial Engine:**
- **Turf.js** (v7.3.3) → Loop detection, polygon extraction, area calculation, centroid computation
- **expo-location** (~v19.0.8) → GPS tracking with high-accuracy mode

> **Diagram to include:** Fig 4.2: Class Diagram (shows how these components connect)

---

## Slide 4: System Architecture & How It Works

**Core Flow (step-by-step):**

```
User presses "Start Run"
        ↓
GPS tracks movement in real-time (expo-location)
        ↓
Path rendered as blue polyline on map (react-native-maps)
        ↓
User presses "Stop Run"
        ↓
System checks for closed loops in the path (Turf.js)
        ↓
  ┌─ Path intersects itself? ──┐
  │ YES                        │ NO
  ↓                            ↓
Extract polygon(s)        Save run, no territory
  ↓
Filter: area ≥ 50 sqm?
  ↓ YES
Calculate center (centroid)
  ↓
Save territory to Convex DB
  ↓
Polygon appears on map for ALL users in real-time
```

> **Diagram to include:** Fig 4.4: Sequence Diagram (Territory Claiming Flow)

---

## Slide 5: System Diagrams

**Show 2-3 key diagrams on this slide (pick the most impactful ones):**

**1. Use Case Diagram (Fig 4.3)**
- 3 Actors: Runner, GPS Hardware, Convex Backend
- 11 Use Cases: Start Run, Track Location, Detect Loop, Claim Territory, Save Run, View Territories, Dev Mode, etc.

**2. Activity Diagram (Fig 4.5)**
- Full workflow from app launch → GPS tracking → loop detection → territory claiming → map rendering
- Two swimlanes: User/Frontend and System/Backend
- 4 decision points, 1 loop structure

**3. Context-Level-0 DFD (Fig 4.6.1)**
- Shows the entire system as one process with Runner, GPS Hardware, and Convex Cloud as external entities

> **Tip:** Use full-slide images of the actual diagrams you generated. One diagram per sub-section of the slide, or dedicate the slide to the 2 most important ones (Use Case + Activity).

---

## Slide 6: Database Design (Data Dictionary)

**Convex Document Database – 2 Tables:**

**Table 1: Runs**

| Column | Type | Description |
|--------|------|-------------|
| _id | ID (auto) | Unique run identifier |
| userId | String | Who performed the run |
| path | Array of {lat, lng} | Full GPS path recorded |
| distance | Float | Distance in meters |
| startTime | Number | Unix timestamp (start) |
| endTime | Number | Unix timestamp (end) |

**Table 2: Territory**

| Column | Type | Description |
|--------|------|-------------|
| _id | ID (auto) | Unique territory identifier |
| coordinates | Array of [lng, lat] | Polygon boundary vertices |
| center | {lat, lng} | Geographic centroid |
| area | Float | Area in square meters (min: 50) |
| ownerId | String | Who claimed this territory |
| claimedAt | Number | Timestamp of claim |

**Indexes:** `runs.by_userId`, `territory.by_ownerId`

> **Diagram to include:** Fig 4.1: Entity-Relationship Diagram

---

## Slide 7: Results & Demo

**What We Achieved:**

1. **Real-Time GPS Tracking** — Smooth blue polyline traces user movement on the map
2. **Automated Loop Detection** — Turf.js correctly identifies simple loops, figure-8 patterns, and filters GPS noise
3. **Territory Persistence** — Claimed polygons save to Convex and appear for all users within seconds
4. **Color-Coded Ownership** — Green (yours), Red (others), Blue (newly claimed this session)
5. **Developer Mode** — Draggable marker for testing without physical movement

**App Screenshots (show 3-4 screenshots in a grid):**
- Home Screen with Map View
- Active Run with Path Trail
- Territory Claimed Successfully (green polygon)
- Multiple Territories on Map (green + red)

> **Tip:** If doing a live demo, show: Start run in Dev Mode → drag marker in a loop → stop run → watch territory appear.

---

## Slide 8: Conclusion & Future Scope

**Key Contributions:**
- Novel mechanic: physical movement → dynamic territory creation (no pre-placed content)
- Real-time multiplayer via Convex (shared-world without WebSocket complexity)
- Geospatial loop detection on mobile devices using Turf.js
- Cross-platform from single TypeScript codebase (React Native + Expo)

**Future Enhancements:**

| Feature | Description |
|---------|-------------|
| User Authentication | Login/signup (replace hardcoded user ID) |
| Territory Conflicts | Handle overlapping claims between users |
| Leaderboards | Rank players by total area claimed |
| Achievements | Milestones based on distance, territories, streaks |
| Offline Mode | Sync territories when reconnected |
| Social Features | Friends, challenges, team-based territory wars |

**Thank You!**
Questions?

---

## Speaker Notes / Tips

- **Slide 2:** Spend ~1 min explaining the problem. Use a comparison with Pokémon GO/Strava to make it relatable.
- **Slide 3:** Don't read the tech list — summarize as "React Native for the app, Convex for real-time cloud, Turf.js for the geometry brain."
- **Slide 4:** This is the most important slide. Walk through the flow slowly. If possible, animate the steps.
- **Slide 5:** Let the diagrams speak. Point out key elements, don't read every label.
- **Slide 6:** Quick overview, 30 seconds max. The tables are backup if someone asks about the database.
- **Slide 7:** Best slide for engagement. Show screenshots or a live demo. Spend 1-2 min here.
- **Slide 8:** End strong. Mention that the core mechanic is novel — no other app does this.
