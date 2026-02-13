# StrideX – Section 4 Diagram Generation Prompts

> **Purpose:** These prompts are designed for AI image generation (Google Veo / Imagen / Gemini) to create professional UML and system diagrams for the StrideX project report, Section 4: System Diagrams.
>
> **Visual Style Reference:** All diagrams should follow the style of a professional university-level engineering project report — clean white background, sharp black outlines, standard UML notation, clearly labeled boxes/arrows/connectors, sans-serif font (like Arial or Calibri), and a minimal color palette (light blue, light green, light yellow fills for shapes, black text, and black or dark gray connector lines). No gradients, no 3D effects, no decorative elements. The look should be flat, print-ready, and formal.

---

## Diagram 1: Entity-Relationship Diagram (ERD)

**Figure Label:** Fig 4.1: Entity-Relationship Diagram

### Prompt:

Generate a clean, professional Entity-Relationship Diagram (ERD) on a plain white background with standard ER notation (Chen notation). The diagram should have the following entities, attributes, and relationships:

**Entities (drawn as rectangles with the entity name in bold at the top):**

1. **User**
   - Attributes (drawn as ovals connected to the entity):
     - `userId` (underlined — this is the primary key)
     - `username`
     - `deviceId`

2. **Run**
   - Attributes:
     - `_id` (underlined — primary key)
     - `userId` (foreign key, shown with dashed underline)
     - `path` (array of coordinates)
     - `distance` (in meters)
     - `startTime`
     - `endTime`

3. **Territory**
   - Attributes:
     - `_id` (underlined — primary key)
     - `ownerId` (foreign key, shown with dashed underline)
     - `coordinates` (polygon vertices)
     - `center` (lat, lng)
     - `area` (in square meters)
     - `claimedAt`

**Relationships (drawn as diamonds between entities):**

- Between **User** and **Run**: Diamond labeled **"Performs"** with cardinality **1:N** (one user performs many runs). The "1" should be on the User side and "N" on the Run side.
- Between **User** and **Territory**: Diamond labeled **"Owns"** with cardinality **1:N** (one user owns many territories). The "1" should be on the User side and "N" on the Territory side.
- Between **Run** and **Territory**: Diamond labeled **"Generates"** with cardinality **1:N** (one run can generate many territories). The "1" should be on the Run side and "N" on the Territory side.

**Layout:** Place User entity at the top center. Run entity at the bottom-left. Territory entity at the bottom-right. Relationship diamonds should be placed on the connecting lines between entities. All attributes should fan out from their respective entities.

**Style:** White background, black outlines, light blue fill for entity rectangles, light yellow fill for relationship diamonds, white fill for attribute ovals, black text throughout, standard sans-serif font. No shadows or 3D effects. Print-ready quality.

---

## Diagram 2: Class Diagram

**Figure Label:** Fig 4.2: Class Diagram

### Prompt:

Generate a clean, professional UML Class Diagram on a plain white background. The diagram should show the following classes with their attributes and methods, using standard UML notation (rectangles divided into three sections: class name, attributes, methods).

**Classes:**

1. **App** (top of diagram)
   - Attributes: (none)
   - Methods:
     - `+ render(): JSX`
   - Note: Wraps app in ConvexProvider

2. **HomeScreen** (center of diagram, the main class)
   - Attributes:
     - `- isTracking: boolean`
     - `- devMode: boolean`
     - `- claimedZones: number`
     - `- territories: Territory[]`
   - Methods:
     - `+ handleStartRun(): void`
     - `+ handleStopRun(): void`
     - `+ renderMap(): JSX`
     - `+ renderTerritories(): JSX`

3. **useLocationTracker** (left side)
   - Attributes:
     - `- location: LocationObject | null`
     - `- path: Coordinate[]`
     - `- isTracking: boolean`
     - `- isMockMode: boolean`
   - Methods:
     - `+ startTracking(): void`
     - `+ stopTracking(): void`
     - `+ setMockLocation(coord): void`
     - `+ clearPath(): void`

4. **GeometryUtils** (right side)
   - Attributes: (none — static class, mark with `<<utility>>` stereotype)
   - Methods:
     - `+ findClosedLoops(path): Polygon[]`
     - `+ smoothPath(path): Coordinate[]`
     - `+ toLineString(coords): LineString`

5. **ConvexBackend – runs.ts** (bottom-left)
   - Attributes: (none — serverless module, mark with `<<serverless>>` stereotype)
   - Methods:
     - `+ saveRun(mutation): void`
     - `+ getMyRuns(query): Run[]`

6. **ConvexBackend – territory.ts** (bottom-right)
   - Attributes: (none — serverless module, mark with `<<serverless>>` stereotype)
   - Methods:
     - `+ getAllTerritory(query): Territory[]`

**Relationships (drawn as connecting lines with UML notation):**

- **App** → **HomeScreen**: Composition (filled diamond on App side), labeled `<<renders>>`
- **HomeScreen** → **useLocationTracker**: Dependency (dashed arrow), labeled `<<uses>>`
- **HomeScreen** → **GeometryUtils**: Dependency (dashed arrow), labeled `<<uses>>`
- **HomeScreen** → **ConvexBackend – runs.ts**: Dependency (dashed arrow), labeled `<<calls>>`
- **HomeScreen** → **ConvexBackend – territory.ts**: Dependency (dashed arrow), labeled `<<queries>>`
- **useLocationTracker** → **expo-location** (small external box): Dependency (dashed arrow), labeled `<<wraps>>`
- **GeometryUtils** → **Turf.js** (small external box): Dependency (dashed arrow), labeled `<<uses>>`

**Style:** White background, black outlines, light blue fill for class name sections, white fill for attributes/methods sections, black text, standard sans-serif font. Class names should be bold. Stereotypes should be in `<<angle brackets>>` and italicized. External library boxes should have light gray fill to differentiate from project classes. No shadows or 3D effects.

---

## Diagram 3: Use Case Diagram

**Figure Label:** Fig 4.3: Use Case Diagram

### Prompt:

Generate a clean, professional UML Use Case Diagram on a plain white background. The diagram should show actors on the outside and use cases within a system boundary box.

**System Boundary:** A large rectangle labeled **"StrideX System"** at the top.

**Actors (drawn as stick figures outside the system boundary):**

1. **Runner** (Primary Actor) — positioned on the LEFT side of the system boundary
2. **GPS Hardware** (System Actor) — positioned on the RIGHT side, at the top
3. **Convex Backend** (System Actor) — positioned on the RIGHT side, at the bottom

**Use Cases (drawn as ovals/ellipses inside the system boundary):**

Connected to **Runner** (lines from Runner to each use case):
- Start Run Session
- Stop Run Session
- View Movement Path on Map
- View Own Territories
- View Others' Territories
- Toggle Dev Mode
- Simulate Movement (Dev Mode)

Connected to **GPS Hardware** (lines from GPS Hardware):
- Track Location in Real-Time

Connected to **Convex Backend** (lines from Convex Backend):
- Save Run to Database
- Retrieve All Territories

**Internal System Relationships (dashed arrows with labels):**
- "Start Run Session" —`<<include>>`→ "Track Location in Real-Time"
- "Stop Run Session" —`<<include>>`→ "Detect Closed Loop"
- "Detect Closed Loop" —`<<include>>`→ "Claim Territory"
- "Claim Territory" —`<<include>>`→ "Save Run to Database"
- "Toggle Dev Mode" —`<<extend>>`→ "Simulate Movement (Dev Mode)"
- "Save Run to Database" is also connected to Convex Backend
- "Retrieve All Territories" is connected to both Convex Backend and feeds "View Own Territories" and "View Others' Territories"

**Layout:** Runner stick figure on the left. System boundary rectangle in the center containing all use case ovals. GPS Hardware and Convex Backend stick figures on the right. Use cases should be arranged vertically inside the system boundary with the run-flow use cases (Start → Track → Stop → Detect → Claim → Save) flowing from top to bottom, and the view/dev use cases grouped on the left side.

**Style:** White background, black outlines, light yellow fill for use case ovals, no fill for actors (standard stick figures), black text, standard sans-serif font. Include and extend relationships should use dashed arrows with the stereotype label. Association lines should be solid. No shadows or 3D effects.

---

## Diagram 4: Sequence Diagram

**Figure Label:** Fig 4.4: Sequence Diagram (Territory Claiming Flow)

### Prompt:

Generate a clean, professional UML Sequence Diagram on a plain white background showing the territory claiming flow in the StrideX application.

**Lifelines (objects shown as rectangles at the top with dashed vertical lines descending):**

From left to right:
1. **Runner** (stick figure actor)
2. **HomeScreen** (UI component)
3. **useLocationTracker** (Hook)
4. **expo-location** (GPS API)
5. **GeometryUtils** (Utility)
6. **Turf.js** (Library)
7. **Convex Backend** (Server)
8. **MapView** (Map component)

**Messages (horizontal arrows between lifelines, numbered sequentially):**

1. Runner → HomeScreen: `Presses "Start Run"`
2. HomeScreen → useLocationTracker: `startTracking()`
3. useLocationTracker → expo-location: `watchPositionAsync()`
4. expo-location → useLocationTracker: `Location update (lat, lng)` — **mark this as a loop/repeated message** with a loop fragment box labeled "For each GPS update"
5. useLocationTracker → HomeScreen: `Updated path array`
6. HomeScreen → MapView: `Render Polyline with path`
7. Runner → HomeScreen: `Presses "Stop Run"`
8. HomeScreen → useLocationTracker: `stopTracking()`
9. HomeScreen → GeometryUtils: `findClosedLoops(path)`
10. GeometryUtils → Turf.js: `lineIntersect(), unkinkPolygon()`
11. Turf.js → GeometryUtils: `Valid polygons (area > 50 sqm)`
12. GeometryUtils → HomeScreen: `Returns detected territories`
13. HomeScreen → Convex Backend: `saveRun(path, territories)`
14. Convex Backend → HomeScreen: `Confirmation (run + territories saved)`
15. HomeScreen → MapView: `Render new territory polygons`

**Activation Bars:** Show activation bars (thin rectangles on the lifelines) for:
- HomeScreen: active from message 1 to message 15
- useLocationTracker: active from message 2 to message 8
- expo-location: active during the loop fragment
- GeometryUtils: active from message 9 to message 12
- Convex Backend: active from message 13 to message 14

**Loop Fragment:** Draw a combined fragment (rectangle with "loop" label) around messages 4, 5, and 6 to indicate that GPS updates repeat continuously.

**Style:** White background, black outlines, light blue fill for lifeline rectangles at top, light green fill for activation bars, black arrows for synchronous messages, dashed arrows for return messages, standard sans-serif font. Message labels should be clear and readable. No shadows or 3D effects.

---

## Diagram 5: Activity Diagram

**Figure Label:** Fig 4.5: Activity Diagram (Run & Territory Claiming Workflow)

### Prompt:

Generate a clean, professional UML Activity Diagram on a plain white background showing the complete run and territory claiming workflow in the StrideX application.

**Swimlanes:** Divide the diagram into TWO vertical swimlanes:
- **Left Swimlane:** "User / App Frontend" (light blue header)
- **Right Swimlane:** "System / Backend" (light green header)

**Activity Flow (using standard UML activity notation: rounded rectangles for activities, diamonds for decisions, thick horizontal bars for fork/join, filled circle for start, bullseye for end):**

**Start** (filled black circle, top of left swimlane)

1. → (Left) **"User opens StrideX app"** (rounded rectangle)
2. → (Right) **"Load existing territories from Convex"** (rounded rectangle)
3. → (Right) **"Render territories on map"** (rounded rectangle)
4. → (Left) **"User presses 'Start Run'"** (rounded rectangle)
5. → (Right) **"Request GPS permission"** (rounded rectangle)
6. → **Decision Diamond**: "Permission granted?"
   - **[No]** → (Left) **"Display alert message"** → merge back to idle state near step 4
   - **[Yes]** → Continue
7. → (Right) **"Subscribe to GPS location updates"** (rounded rectangle)
8. → **Loop start** — draw a loop box or backward arrow indicating repetition:
   - → (Right) **"Receive GPS coordinate"** (rounded rectangle)
   - → (Right) **"Append to path array"** (rounded rectangle)
   - → (Left) **"Render updated path polyline on map"** (rounded rectangle)
   - → **Decision Diamond**: "User pressed Stop?"
     - **[No]** → loop back to "Receive GPS coordinate"
     - **[Yes]** → Continue
9. → (Right) **"Stop GPS subscription"** (rounded rectangle)
10. → (Right) **"Call findClosedLoops(path)"** (rounded rectangle)
11. → (Right) **"Apply smoothPath() filter"** (rounded rectangle)
12. → **Decision Diamond**: "Closed loops detected?"
    - **[No]** → (Right) **"Save run with 0 territories"** → (Left) **"Display 'No zones claimed'"** → **End**
    - **[Yes]** → Continue
13. → **For each loop** (iteration notation):
    - → (Right) **"Calculate polygon area"** (rounded rectangle)
    - → **Decision Diamond**: "Area >= 50 sqm?"
      - **[No]** → **"Discard (GPS noise)"** → next iteration
      - **[Yes]** → (Right) **"Add to claimed territories list"** → next iteration
14. → (Right) **"Save run + territories to Convex via saveRun mutation"** (rounded rectangle)
15. → (Left) **"Render new territories as blue polygons"** (rounded rectangle)
16. → (Left) **"Display stats (zones claimed count)"** (rounded rectangle)

**End** (bullseye symbol, bottom of left swimlane)

**Style:** White background, black outlines, light blue fill for activities in the user/frontend swimlane, light green fill for activities in the system/backend swimlane, white fill for decision diamonds with bold condition text on the outgoing branches ([Yes], [No]), black arrows for flow, standard sans-serif font. Start node is a filled black circle. End node is a filled circle inside a larger circle (bullseye). No shadows or 3D effects.

---

## Diagram 6: Context-Level-0 DFD

**Figure Label:** Fig 4.6.1: Context-Level-0 Data Flow Diagram

### Prompt:

Generate a clean, professional Context-Level-0 Data Flow Diagram (DFD) on a plain white background using standard DFD notation (Gane-Sarson or Yourdon-DeMarco style).

**Central Process (drawn as a large rounded rectangle or circle in the center):**
- **"0.0 StrideX System"**

**External Entities (drawn as rectangles on the outside, positioned around the central process):**

1. **Runner** (top-left) — represents the end user
2. **GPS Hardware** (top-right) — represents the device's GPS sensor
3. **Convex Cloud Database** (bottom-center) — represents the backend data store

**Data Flows (drawn as labeled arrows between entities and the central process):**

From **Runner** → StrideX System:
- "Run start/stop commands"
- "Dev mode toggle"

From **GPS Hardware** → StrideX System:
- "Real-time GPS coordinates (lat, lng)"

From **StrideX System** → Runner:
- "Interactive map with territories"
- "Movement path visualization"
- "Run statistics (zones claimed)"

From **StrideX System** → Convex Cloud Database:
- "Run records (path, distance, timestamps)"
- "Territory records (polygon, area, owner)"

From **Convex Cloud Database** → StrideX System:
- "Stored run history"
- "All territory data"

**Layout:** Central process circle in the middle. Runner entity at top-left. GPS Hardware entity at top-right. Convex Cloud Database entity at the bottom. All data flow arrows should have clear labels and arrowheads indicating direction.

**Style:** White background, black outlines, light blue fill for the central process circle, light gray fill for external entity rectangles, black text for labels, arrows should have clear labels written along them, standard sans-serif font. No shadows or 3D effects.

---

## Diagram 7: Context-Level-1 DFD

**Figure Label:** Fig 4.6.2: Context-Level-1 Data Flow Diagram

### Prompt:

Generate a clean, professional Level-1 Data Flow Diagram (DFD) on a plain white background that expands the "StrideX System" from the Context-Level-0 DFD into its major internal processes.

**External Entities (same as Level-0, drawn as rectangles on the edges):**

1. **Runner** (left side)
2. **GPS Hardware** (top)
3. **Convex Cloud Database** (bottom) — drawn as an open-ended rectangle (data store notation)

**Internal Processes (drawn as numbered circles or rounded rectangles):**

1. **1.0 Location Tracking** (top-left area)
   - Receives raw GPS data from GPS Hardware
   - Applies smoothing filter
   - Outputs clean coordinate stream

2. **2.0 Path Management** (top-right area)
   - Accumulates coordinates into path array
   - Provides path data for map rendering

3. **3.0 Loop Detection** (center)
   - Receives complete path from Path Management
   - Analyzes path for self-intersections
   - Extracts closed polygons
   - Filters polygons by minimum area threshold (50 sqm)

4. **4.0 Territory Management** (bottom-right)
   - Receives valid territories from Loop Detection
   - Persists claimed territories to Convex Database
   - Retrieves all territories for map rendering

5. **5.0 Map Rendering** (center-left)
   - Receives territory data from Territory Management
   - Receives path data from Path Management
   - Renders the complete visual map interface for the Runner

**Data Stores:**
- **D1: Convex Database** (bottom, open-ended rectangle)
  - Stores: Runs table, Territory table

**Data Flows (labeled arrows):**

- GPS Hardware → 1.0: "Raw GPS coordinates"
- 1.0 → 2.0: "Filtered coordinates"
- Runner → 2.0: "Start/Stop run commands"
- 2.0 → 3.0: "Complete path array"
- 2.0 → 5.0: "Path polyline data"
- 3.0 → 4.0: "Detected territory polygons"
- 4.0 → D1: "Run records, Territory records"
- D1 → 4.0: "Stored territory data"
- 4.0 → 5.0: "All territory data (polygons, colors)"
- 5.0 → Runner: "Interactive map display (territories, path, stats)"

**Style:** White background, black outlines, light blue fill for process circles, light gray fill for external entity rectangles, open-ended rectangles (two parallel lines) for data stores, black text for all labels, labeled arrows with clear arrowheads, standard sans-serif font. No shadows or 3D effects.

---

## Diagram 8: Context-Level-2 DFD – Run Tracking

**Figure Label:** Fig 4.6.3: Context-Level-2 Data Flow Diagram For Run Tracking

### Prompt:

Generate a clean, professional Level-2 Data Flow Diagram (DFD) on a plain white background that expands Process 1.0 (Location Tracking) and Process 2.0 (Path Management) from the Level-1 DFD into their sub-processes.

**External Entities:**
- **GPS Hardware** (top)
- **Runner** (left)

**Sub-Processes of 1.0 (Location Tracking):**

1. **1.1 Request Permission** (top-left)
   - Runner → 1.1: "App launch / Start run"
   - 1.1 → Expo Location API: "requestForegroundPermissionsAsync()"
   - Expo Location API → 1.1: "Permission granted / denied"

2. **1.2 Subscribe to GPS Updates** (top-center)
   - 1.1 → 1.2: "Permission granted signal"
   - 1.2 → Expo Location API: "watchPositionAsync(accuracy: High)"

3. **1.3 Receive Raw Coordinates** (top-right)
   - Expo Location API → 1.3: "Raw location update (lat, lng, timestamp)"

4. **1.4 Apply Smoothing Filter** (middle-right)
   - 1.3 → 1.4: "Raw coordinate"
   - 1.4 processes: "smoothPath() — removes points closer than 5m threshold"
   - 1.4 outputs: "Filtered coordinate"

**Sub-Processes of 2.0 (Path Management):**

5. **2.1 Append to Path Array** (middle-center)
   - 1.4 → 2.1: "Filtered coordinate"
   - 2.1 → D1 (In-Memory State): "Updated path array"

6. **2.2 Update Map Polyline** (bottom-center)
   - D1 (In-Memory State) → 2.2: "Current path array"
   - 2.2 → Runner: "Rendered blue polyline on map (react-native-maps Polyline component)"

**Data Stores:**
- **D1: In-Memory State** (center, open-ended rectangle) — "Path array stored in React state"
- **Expo Location API** (shown as external system/entity at the top-right)

**Style:** White background, black outlines, light blue fill for sub-process circles, light gray fill for external entity rectangles, open-ended rectangles for data stores, black text, labeled arrows with clear arrowheads, standard sans-serif font. Number each sub-process clearly (1.1, 1.2, 1.3, 1.4, 2.1, 2.2). No shadows or 3D effects.

---

## Diagram 9: Context-Level-2 DFD – Territory Claiming

**Figure Label:** Fig 4.6.4: Context-Level-2 Data Flow Diagram For Territory Claiming

### Prompt:

Generate a clean, professional Level-2 Data Flow Diagram (DFD) on a plain white background that expands Process 3.0 (Loop Detection) and Process 4.0 (Territory Management) from the Level-1 DFD into their sub-processes.

**External Entities:**
- **Runner** (left side — receives the final map output)

**Sub-Processes of 3.0 (Loop Detection):**

1. **3.1 Convert Path to LineString** (top-left)
   - Input: "Complete path array" (from Path Management)
   - 3.1 → Turf.js: "turf.lineString(coordinates)"

2. **3.2 Close the Path** (top-center)
   - 3.1 → 3.2: "LineString geometry"
   - 3.2 process: "Connect last point to first point to close the ring"

3. **3.3 Create Polygon** (top-right)
   - 3.2 → 3.3: "Closed ring coordinates"
   - 3.3 → Turf.js: "turf.polygon(coordinates)"

4. **3.4 Unkink Polygon** (middle-right)
   - 3.3 → 3.4: "Potentially self-intersecting polygon"
   - 3.4 → Turf.js: "turf.unkinkPolygon() — splits into simple polygons"
   - Output: "Array of simple (non-self-intersecting) polygons"

5. **3.5 Filter by Area** (middle-center)
   - 3.4 → 3.5: "Array of simple polygons"
   - 3.5 → Turf.js: "turf.area() — calculate area of each polygon"
   - 3.5 filters: "Keep only polygons with area >= 50 square meters"
   - Output: "Valid territory polygons"

6. **3.6 Calculate Centers** (middle-left)
   - 3.5 → 3.6: "Valid territory polygons"
   - 3.6 → Turf.js: "turf.centroid() — compute geographic center"
   - Output: "Territories with coordinates + center + area"

**Sub-Processes of 4.0 (Territory Management):**

7. **4.1 Save Run Record** (bottom-left)
   - Input: "Path array, distance, timestamps"
   - 4.1 → D1 (Convex Database): "Convex saveRun mutation — inserts into runs table"

8. **4.2 Save Territory Records** (bottom-center)
   - 3.6 → 4.2: "Territory data (coordinates, center, area)"
   - 4.2 → D1 (Convex Database): "Insert into territory table within saveRun mutation"

9. **4.3 Query All Territories** (bottom-right, top area)
   - D1 (Convex Database) → 4.3: "All territory records from territory table"
   - 4.3 → 4.4: "Complete territory dataset"

10. **4.4 Render Polygons on Map** (bottom-right, bottom area)
    - 4.3 → 4.4: "Territory data with owner info"
    - 4.4 → Runner: "Colored polygon overlays on map (green = own, red = others, blue = new)"
    - 4.4 uses: "react-native-maps Polygon components"

**Data Stores:**
- **D1: Convex Database** (bottom, open-ended rectangle) — "runs table + territory table"
- **Turf.js** (shown as external system/entity on the right side)

**Style:** White background, black outlines, light blue fill for sub-process circles of 3.x (Loop Detection), light green fill for sub-process circles of 4.x (Territory Management) to visually differentiate the two expanded processes, light gray fill for external entities, open-ended rectangles for data stores, black text, labeled arrows with clear arrowheads, standard sans-serif font. Number each sub-process clearly (3.1 through 3.6 and 4.1 through 4.4). No shadows or 3D effects.

---

## Summary Table

| # | Diagram Name | Figure Label | Key Elements |
|---|-------------|-------------|--------------|
| 1 | Entity-Relationship Diagram | Fig 4.1 | 3 entities (User, Run, Territory), 3 relationships (Performs, Owns, Generates), all attributes |
| 2 | Class Diagram | Fig 4.2 | 6 classes (App, HomeScreen, useLocationTracker, GeometryUtils, ConvexBackend runs, ConvexBackend territory), 2 external libs |
| 3 | Use Case Diagram | Fig 4.3 | 3 actors (Runner, GPS Hardware, Convex Backend), 11 use cases with include/extend |
| 4 | Sequence Diagram | Fig 4.4 | 8 lifelines, 15 messages showing territory claiming flow with loop fragment |
| 5 | Activity Diagram | Fig 4.5 | 2 swimlanes (User/Frontend, System/Backend), ~16 activities, 4 decisions, 1 loop |
| 6 | Context-Level-0 DFD | Fig 4.6.1 | 1 central process, 3 external entities, 7 data flows |
| 7 | Context-Level-1 DFD | Fig 4.6.2 | 5 processes, 3 external entities, 1 data store, ~10 data flows |
| 8 | Context-Level-2 DFD (Run Tracking) | Fig 4.6.3 | 6 sub-processes (1.1–1.4, 2.1–2.2), in-memory data store, Expo Location API |
| 9 | Context-Level-2 DFD (Territory Claiming) | Fig 4.6.4 | 10 sub-processes (3.1–3.6, 4.1–4.4), Convex Database, Turf.js external |

---

## General Visual Guidelines (Apply to ALL diagrams)

- **Background:** Pure white (#FFFFFF)
- **Outlines:** Black (#000000), 1-2px weight
- **Primary Fill Color:** Light blue (#D6EAF8) for main shapes
- **Secondary Fill Color:** Light green (#D5F5E3) for secondary/backend shapes
- **Tertiary Fill Color:** Light yellow (#FEF9E7) for relationship diamonds or decision shapes
- **External Entity Fill:** Light gray (#F2F3F4)
- **Text:** Black, sans-serif font (Arial/Calibri), 10-12pt equivalent
- **Arrows:** Black, solid for data/control flow, dashed for dependencies/returns
- **No gradients, shadows, 3D effects, or decorative borders**
- **Aspect ratio:** Landscape (wider than tall) for all diagrams
- **Resolution:** High resolution, print-ready quality (300 DPI equivalent)
- **All labels must be clearly readable and not overlapping**
