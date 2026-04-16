"""
Updates the StrideX Project Report .docx to reflect all new features:
  Auth, Mohalla Wars, Leaderboards, Fitness/Wellness, Rank System, etc.
Preserves original formatting; only modifies text content.
"""

from docx import Document
from docx.shared import Pt
from copy import deepcopy
import os

SRC = os.path.join(os.path.dirname(__file__), "StrideX_Project_Report - back pages.docx")
DST = os.path.join(os.path.dirname(__file__), "StrideX_Project_Report - back pages (updated).docx")

doc = Document(SRC)
paras = doc.paragraphs


# ── helpers ──────────────────────────────────────────────────────────

def set_text(para, new_text):
    """Replace paragraph text, keeping the first run's formatting."""
    if not para.runs:
        para.text = new_text
        return
    fmt = para.runs[0].font
    for run in para.runs:
        run.text = ""
    para.runs[0].text = new_text


def find(start_text, start_idx=0):
    """Return index of paragraph whose text starts with start_text."""
    for i, p in enumerate(paras):
        if i >= start_idx and p.text.strip().startswith(start_text):
            return i
    return -1


def insert_paragraph_after(para, text):
    """Insert a new paragraph after the given one, copying its style."""
    new_p = deepcopy(para._element)
    para._element.addnext(new_p)
    from docx.text.paragraph import Paragraph
    new_para = Paragraph(new_p, para._parent)
    set_text(new_para, text)
    return new_para


# ── CHAPTER 1 ────────────────────────────────────────────────────────

# 1.1 Introduction — rewrite body paragraphs
idx = find("StrideX is a cross-platform mobile application designed to revolutionize")
if idx >= 0:
    set_text(paras[idx],
        "StrideX is a cross-platform mobile application designed to revolutionize the way people "
        "interact with outdoor physical activity by introducing a gamified, location-based "
        "territory claiming mechanic paired with comprehensive fitness tracking and community "
        "competition. In an era where sedentary lifestyles and screen-time dependency are growing "
        "public health concerns, traditional fitness tracking applications often fail to provide "
        "long-term engagement beyond basic step counts and distance logs. StrideX addresses this "
        "challenge by transforming the physical act of walking or running into a strategic, "
        "competitive, and visually rewarding game experience, enriched with daily fitness "
        "monitoring, hydration tracking, wellness features, and a unique Indian twist called "
        "\"Mohalla Wars\" — locality-based team competition.")

idx = find("At its core, the application empowers")
if idx >= 0:
    set_text(paras[idx],
        "At its core, the application empowers users to claim real-world geographic areas as "
        "their own territories simply by moving through them. As a user begins a run, the app "
        "activates real-time GPS tracking, plotting their movement path as a visible polyline on "
        "an interactive Google Map. The system continuously monitors the user's trajectory for "
        "self-intersections — when the user's path crosses over itself, forming a closed loop, the "
        "application automatically detects this event, extracts the enclosed polygon, calculates "
        "its area, and registers it as a claimed territory in the database. The app now computes "
        "actual distance covered using Turf.js and estimates calories burned for each run.")

idx = find("Claimed territories are rendered as colored polygons directly")
if idx >= 0:
    set_text(paras[idx],
        "Claimed territories are rendered as colored polygons directly on the map, with each "
        "user's territories displayed in a unique color derived from their identity. Users "
        "authenticate via Clerk (supporting Google OAuth and email/password) and select their "
        "mohalla (locality/ward) during registration using GPS-based reverse geocoding. "
        "Individual territory claims aggregate into the user's mohalla score, fueling the "
        "\"Mohalla Wars\" leaderboard — a locality-based team competition that serves as the "
        "application's Indian USP. A rank progression system inspired by Indian culture "
        "(Pathfinder, Strider, Trailblazer, Zamindar, Raja, Maharaja) rewards users as they "
        "claim more territory.")

idx = find("The backend is powered by Convex, a modern real-time")
if idx >= 0:
    set_text(paras[idx],
        "The backend is powered by Convex, a modern real-time Backend-as-a-Service (BaaS) "
        "platform that provides instant data synchronization across all connected clients. "
        "This means that when one user claims a territory, all other users see the update in "
        "real-time on their maps. The application now features five database tables (users, "
        "mohallas, runs, territory, dailyLogs) and a comprehensive set of serverless functions "
        "for user management, mohalla CRUD, fitness logging, and leaderboard computation.")

idx = find("Additionally, StrideX includes a Developer Mode")
if idx >= 0:
    set_text(paras[idx],
        "The application features a five-tab navigation structure: Map (territory claiming), "
        "Dashboard (daily stats, weekly charts, fitness goals), Leaderboard (global rankings "
        "and Mohalla Wars), Wellness (hydration tracker, mental math mini-game, daily tips, "
        "reminders), and Profile (rank badge, personal stats, run history). Additionally, "
        "StrideX includes a Developer Mode that allows testing via a draggable map marker "
        "without requiring physical GPS movement.")

idx = find("By merging fitness tracking with competitive gamification")
if idx >= 0:
    set_text(paras[idx],
        "By merging fitness tracking with competitive gamification, community-based mohalla "
        "competition, daily wellness monitoring, and real-time geospatial computing, StrideX "
        "aims to inspire users to step outside, explore their neighborhoods, and engage in a "
        "novel form of location-based recreation that is physically beneficial, intellectually "
        "stimulating, and uniquely Indian in its community-oriented competitive design.")


# 1.2 Aims — add new aims
idx = find("Gamified Fitness Engagement: To provide")
if idx >= 0:
    set_text(paras[idx],
        "Gamified Fitness Engagement: To provide a game-like incentive for users to walk, run, "
        "and explore outdoor environments by rewarding physical movement with virtual territory "
        "ownership and rank progression.")

idx = find("Cross-Platform Accessibility: To deliver")
if idx >= 0:
    set_text(paras[idx],
        "Cross-Platform Accessibility: To deliver a seamless and consistent experience across "
        "both Android and iOS devices using a single, unified codebase built with React Native "
        "and Expo.")
    p = paras[idx]
    insert_paragraph_after(p,
        "Community-Based Competition (Mohalla Wars): To enable locality-based team competition "
        "where individual territory claims aggregate into a shared mohalla score, fostering "
        "neighborhood pride and collective fitness motivation — the application's Indian USP.")
    # Need to re-get paras since we inserted
    paras_list = doc.paragraphs
    # Insert another after the one we just added
    for j, pp in enumerate(paras_list):
        if pp.text.startswith("Community-Based Competition"):
            insert_paragraph_after(pp,
                "Comprehensive Fitness & Wellness Tracking: To provide daily fitness parameters "
                "(distance, calories, duration), hydration tracking, mental math exercises, "
                "wellness tips, and workout reminders — transforming the app into a holistic "
                "fitness companion beyond territory claiming.")
            break

idx = find("In short, StrideX aims to make physical activity")
if idx >= 0:
    set_text(paras[idx],
        "In short, StrideX aims to make physical activity more engaging, competitive, and "
        "community-driven by turning every outdoor run or walk into a strategic territory-claiming "
        "mission that represents the user's mohalla in locality-wide competition.")


# 1.2.2 Objectives — add new objectives
idx = find("StrideX enables users to claim geographic territories")
if idx >= 0:
    set_text(paras[idx],
        "StrideX enables users to claim geographic territories through physical movement, "
        "combining fitness tracking with real-time competitive gameplay and community-based "
        "mohalla competition. The specific objectives are:")

idx = find("Provide Developer Testing Mode:")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Implement User Authentication: Integrate Clerk SDK with Google OAuth and email/password "
        "sign-in, connected to Convex via authenticated queries and mutations.")
    for pp in doc.paragraphs:
        if pp.text.startswith("Implement User Authentication: Integrate Clerk"):
            insert_paragraph_after(pp,
                "Build Mohalla Wars System: Implement locality detection via reverse geocoding, "
                "mohalla assignment during registration, and aggregate leaderboards where "
                "neighborhoods compete based on collective territory claimed.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Build Mohalla Wars System"):
            insert_paragraph_after(pp,
                "Develop Multi-Screen Navigation: Build a five-tab navigation structure (Map, "
                "Dashboard, Leaderboard, Wellness, Profile) using React Navigation with bottom tabs.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Develop Multi-Screen Navigation"):
            insert_paragraph_after(pp,
                "Track Daily Fitness Parameters: Auto-populate distance, duration, and estimated "
                "calories from completed runs; provide a hydration tracker, daily goals, and "
                "weekly progress charts on the Dashboard screen.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Track Daily Fitness Parameters"):
            insert_paragraph_after(pp,
                "Implement Wellness Features: Provide a mental math mini-game, rotating daily "
                "wellness tips, and workout/hydration reminder support via expo-notifications.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Implement Wellness Features: Provide"):
            insert_paragraph_after(pp,
                "Implement Rank Progression: Create a six-tier rank system (Pathfinder, Strider, "
                "Trailblazer, Zamindar, Raja, Maharaja) based on total area claimed, with rank "
                "badges displayed on profiles and leaderboards.")
            break

idx = find("These objectives together aim to make StrideX")
if idx >= 0:
    set_text(paras[idx],
        "These objectives together aim to make StrideX an efficient, engaging, and technically "
        "robust platform for gamified location-based fitness tracking with a unique Indian "
        "community competition element.")


# 1.4 Problem Definition — add community gap bullet
idx = find("Technical Barriers in Real-Time Geospatial Processing:")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Absence of Community-Based Fitness Competition: No existing fitness or territory app "
        "ties individual physical activity to neighborhood or locality-level pride. Users "
        "exercise in isolation without any mechanism to represent their community. The concept "
        "of mohalla-based team competition — where a user's runs contribute to their "
        "neighborhood's collective score — is entirely absent from the market.")


# 1.5 Plan of Work — update phases
idx = find("Database Design: Defining the Convex schema with runs and territory tables.")
if idx >= 0:
    set_text(paras[idx],
        "Database Design: Defining the Convex schema with five tables — users, mohallas, runs, "
        "territory, and dailyLogs — with appropriate indexes for efficient querying.")

idx = find("UI/UX Design: Designing a single-screen map-centric")
if idx >= 0:
    set_text(paras[idx],
        "UI/UX Design: Designing a five-screen tab-based interface (Map, Dashboard, Leaderboard, "
        "Wellness, Profile) with authentication screens and mohalla onboarding flow.")

idx = find("Algorithm Design: Designing the closed-loop detection")
if idx >= 0:
    set_text(paras[idx],
        "Algorithm Design: Designing the closed-loop detection algorithm using Turf.js with a "
        "minimum area threshold of 50 square meters, plus distance calculation using turf.length() "
        "and calorie estimation algorithms.")

# Phase 3 activities — update
idx = find("Map Rendering: Building the HomeScreen with MapView")
if idx >= 0:
    set_text(paras[idx],
        "Map Rendering: Building the HomeScreen with MapView, polygon overlays with per-user "
        "coloring, polyline rendering, and live distance tracking.")

idx = find("Backend Integration: Connecting to Convex with saveRun mutations")
if idx >= 0:
    set_text(paras[idx],
        "Backend Integration: Connecting to Convex with saveRun mutations (with auto-updating "
        "user stats, mohalla aggregates, and daily logs), leaderboard queries, fitness logging, "
        "and user/mohalla management functions.")

idx = find("Developer Mode: Implementing a toggle-able dev mode")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Authentication Module: Integrating Clerk SDK with Google OAuth and email/password, "
        "including sign-in, sign-up, and email verification screens.")
    for pp in doc.paragraphs:
        if pp.text.startswith("Authentication Module: Integrating Clerk"):
            insert_paragraph_after(pp,
                "Mohalla Wars System: Implementing reverse geocoding for locality detection, "
                "mohalla selection during onboarding, and aggregate leaderboard computation.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Mohalla Wars System: Implementing reverse"):
            insert_paragraph_after(pp,
                "Navigation & Screens: Building five-tab navigation with React Navigation, "
                "Dashboard (daily stats, weekly charts), Leaderboard (global + Mohalla Wars), "
                "Wellness (hydration tracker, mental math, tips), and Profile (rank, stats, history).")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Navigation & Screens: Building five-tab"):
            insert_paragraph_after(pp,
                "Rank System: Implementing six-tier rank progression (Pathfinder through Maharaja) "
                "with automatic rank updates on each run and visual rank badges on profiles.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Rank System: Implementing six-tier"):
            insert_paragraph_after(pp,
                "Demo Data Seeding: Creating a seed script with 8 mohallas across "
                "Gandhinagar/Ahmedabad and 12 demo users with territories for presentation.")
            break

idx = find("Gathering user feedback for future features: authentication")
if idx >= 0:
    set_text(paras[idx],
        "Gathering user feedback for future features: offline support, territory conflict "
        "resolution with geometric operations, push notification scheduling, social challenges.")


# ── CHAPTER 2 ────────────────────────────────────────────────────────

# 2.1.1 Frontend — add new technologies after react-native-maps
idx = find("react-native-maps (v1.20.1):")
if idx >= 0:
    p = paras[idx]
    techs = [
        ("@clerk/clerk-expo (v2.19.30): Authentication SDK for React Native/Expo that provides "
         "Google OAuth and email/password sign-in, session management via secure token storage, "
         "and integration with Convex's authenticated queries through the ConvexProviderWithClerk bridge."),
        ("@react-navigation/native + @react-navigation/bottom-tabs (v7.x): The navigation "
         "framework providing a five-tab bottom tab navigator (Map, Dashboard, Leaderboard, "
         "Wellness, Profile) and a native stack navigator for authentication screens (Sign In, "
         "Sign Up)."),
        ("expo-secure-store (~v15.0.8): Provides encrypted key-value storage on the device, "
         "used to securely persist Clerk authentication tokens between app sessions."),
        ("expo-web-browser (~v15.0.10): Handles OAuth redirect flows by opening the system "
         "browser for Google sign-in and returning control to the app upon completion."),
        ("expo-notifications (v0.32.16): Enables local push notifications for workout reminders "
         "and periodic hydration reminders scheduled during active hours."),
    ]
    current = p
    for t in techs:
        current = insert_paragraph_after(current, t)

# 2.1.2 Backend — add Clerk integration note
idx = find("Convex (v1.31.6): A real-time Backend-as-a-Service")
if idx >= 0:
    set_text(paras[idx],
        "Convex (v1.31.6): A real-time Backend-as-a-Service (BaaS) platform that serves as the "
        "complete backend infrastructure. Convex provides Real-Time Queries (the useQuery hook "
        "automatically re-renders the UI whenever underlying data changes), Mutations (server-side "
        "functions for writing data with automatic validation), Schema Enforcement (strongly-typed "
        "database schemas), Serverless Functions (backend logic runs without managing servers), "
        "Auto-Generated TypeScript Types for end-to-end type safety, and native integration with "
        "Clerk for authenticated queries via ConvexProviderWithClerk.")

# 2.1.3 Database — update count
idx = find("Convex Document Database: A serverless, real-time document database")
if idx >= 0:
    set_text(paras[idx],
        "Convex Document Database: A serverless, real-time document database that stores data as "
        "JSON-like documents within tables. Each document has a system-generated _id field and a "
        "_creationTime timestamp. The database enforces a schema defined in convex/schema.ts. "
        "The database now consists of five tables — users, mohallas, runs, territory, and "
        "dailyLogs — with defined indexes for efficient querying on userId, ownerId, clerkId, "
        "mohallaId, totalArea, city, and composite user+date.")

# After Google Maps — add reverse geocoding note
idx = find("Google Maps Platform: Provides the base map tiles")
if idx >= 0:
    set_text(paras[idx],
        "Google Maps Platform: Provides the base map tiles rendered by react-native-maps with "
        "PROVIDER_GOOGLE. Requires a Google Maps API key. Additionally, the Expo Location "
        "reverse geocoding API (Location.reverseGeocodeAsync) is used during registration to "
        "detect the user's locality/ward for mohalla assignment — a key component of the "
        "Mohalla Wars feature.")

# 2.3 Problem Statement — add community gap
idx = find("Technical Gap: Real-time closed-loop detection")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Community Gap: No existing fitness or territory application ties individual exercise "
        "to neighborhood-level collective competition. Users lack a mechanism to represent their "
        "locality or community through their physical activity, missing an opportunity for "
        "social motivation rooted in local pride.")

# 2.4 Project's Contribution — add Mohalla Wars
idx = find("Geographic Equality: Since territory is generated")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Community-Driven Competition (Mohalla Wars): StrideX introduces locality-based team "
        "competition where individual territory claims aggregate into a mohalla's collective "
        "score. This \"Mohalla Wars\" system — where neighborhoods compete on a shared "
        "leaderboard — represents a novel Indian-centric USP that combines fitness gamification "
        "with community pride, absent from all existing applications.")
    for pp in doc.paragraphs:
        if pp.text.startswith("Community-Driven Competition (Mohalla Wars)"):
            insert_paragraph_after(pp,
                "Holistic Fitness Platform: Beyond territory claiming, StrideX provides daily "
                "fitness tracking (distance, calories, duration), hydration monitoring, mental "
                "math exercises, wellness tips, and a six-tier rank progression system — "
                "transforming a single-mechanic game into a comprehensive fitness companion.")
            break


# ── CHAPTER 3 ────────────────────────────────────────────────────────

# 3.1 User Characteristics — update intro
idx = find("StrideX is designed for two distinct user groups")
if idx >= 0:
    set_text(paras[idx],
        "StrideX is designed for three distinct user groups, each with specific roles and "
        "technical aptitudes.")

idx = find("Technical Expertise: Low to Medium. The app uses a minimal, single-screen")
if idx >= 0:
    set_text(paras[idx],
        "Technical Expertise: Low to Medium. The app uses an intuitive five-tab navigation "
        "interface with clear visual cues.")

# Add key privileges
idx = find("View all territories (own in green, others")
if idx >= 0:
    p = paras[idx]
    set_text(p, "View all territories (own in green, others' in unique per-user colors).")
    insert_paragraph_after(p, "View personal dashboard with daily stats, weekly progress, and fitness goals.")
    for pp in doc.paragraphs:
        if pp.text.startswith("View personal dashboard with daily stats"):
            insert_paragraph_after(pp, "Track hydration and access wellness features (mental math, daily tips).")
            break

# After secondary users — add third user group
idx = find("Frequency of Use: Sporadic to regular, driven by competitive motivation.")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p, "3.1.3. Mohalla Representatives (Tertiary Users)")
    for pp in doc.paragraphs:
        if pp.text.startswith("3.1.3. Mohalla Representatives"):
            insert_paragraph_after(pp,
                "Role: Users primarily motivated by representing their locality (mohalla) on "
                "the Mohalla Wars leaderboard, driven by neighborhood pride.")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Role: Users primarily motivated by representing"):
            p2 = insert_paragraph_after(pp, "Characteristics:")
            insert_paragraph_after(p2,
                "Demographics: Community-oriented individuals who identify with their "
                "neighborhood. Frequency of Use: Regular, driven by mohalla leaderboard standing.")
            break

# Technology Stack — update
idx = find("Mobile Framework: React Native (v0.81.5) with Expo")
if idx >= 0:
    set_text(paras[idx],
        "Mobile Framework: React Native (v0.81.5) with Expo (~v54.0.32).")

idx = find("Location API: expo-location (~v19.0.8).")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p, "Authentication: Clerk SDK (@clerk/clerk-expo v2.19.30) with Google OAuth.")
    for pp in doc.paragraphs:
        if pp.text.startswith("Authentication: Clerk SDK"):
            insert_paragraph_after(pp,
                "Navigation: React Navigation (@react-navigation/native v7.x, bottom-tabs, native-stack).")
            break
    for pp in doc.paragraphs:
        if pp.text.startswith("Navigation: React Navigation"):
            insert_paragraph_after(pp,
                "Notifications: expo-notifications (v0.32.16) for local push reminders.")
            break

# Assumptions — update "Single User Per Device"
idx = find("Single User Per Device: The current implementation uses a hardcoded")
if idx >= 0:
    set_text(paras[idx],
        "Authenticated Users: The application requires user authentication via Clerk (Google "
        "OAuth or email/password). Each user has a unique profile with mohalla affiliation, "
        "rank, and cumulative statistics.")

# Dependencies — add Clerk
idx = find("React Native Maps Compatibility:")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p,
        "Clerk Authentication Service: User authentication depends on Clerk's cloud service "
        "for OAuth flows, session management, and JWT token issuance. Clerk downtime would "
        "prevent new sign-ins (existing sessions remain cached locally via expo-secure-store).")


# ── CHAPTER 4 ────────────────────────────────────────────────────────

# 4.1 ERD
idx = find("The StrideX ERD consists of two primary entities")
if idx >= 0:
    set_text(paras[idx],
        "The StrideX ERD consists of five primary entities: User (identified by clerkId, with "
        "name, email, rank, and cached stats), Mohalla (identified by name, city, state, with "
        "aggregate stats and member count), Run (a session containing GPS path, distance, "
        "duration, calories, and timestamps, related to User via userId), Territory (a claimed "
        "polygon with coordinates, center, area, and ownership, related to User via ownerId), "
        "and DailyLog (daily fitness metrics including distance, calories, water intake, related "
        "to User via userId). User has a many-to-one relationship with Mohalla, one-to-many "
        "with Run, Territory, and DailyLog.")

# 4.2 Class Diagram
idx = find("A class diagram is a visual representation in UML that depicts the structure")
if idx >= 0:
    set_text(paras[idx],
        "A class diagram is a visual representation in UML that depicts the structure and "
        "relationships of classes within a software system. The StrideX class diagram includes: "
        "App (root component with ClerkProvider and ConvexProviderWithClerk), AppNavigator "
        "(bottom tab navigator with 5 screens), AuthNavigator (stack navigator for SignIn/"
        "SignUp), HomeScreen (map UI with territory coloring and live distance), DashboardScreen "
        "(daily stats, weekly chart, goals), LeaderboardScreen (global + Mohalla Wars tabs), "
        "WellnessScreen (hydration tracker, mental math, tips), ProfileScreen (rank badge, "
        "stats, run history), MohallaSelectScreen (onboarding with reverse geocoding), "
        "useLocationTracker (custom hook for GPS state management), GeometryUtils (static "
        "utility with findClosedLoops, computePathDistance, estimateCalories), RankUtils "
        "(getRank, getRankProgress, formatArea), and ConvexBackend modules (users.ts, "
        "mohallas.ts, runs.ts, territory.ts, fitness.ts, leaderboard.ts, seed.ts).")

# 4.3 Use Case
idx = find("A use case diagram depicts the interactions between actors")
if idx >= 0:
    set_text(paras[idx],
        "A use case diagram depicts the interactions between actors and the system. Actors in "
        "StrideX include Runner (primary actor), GPS Hardware (system actor), Convex Backend "
        "(system actor), and Clerk Auth (system actor). Use cases include: Sign In / Sign Up "
        "(via Google OAuth or email), Select Mohalla (with reverse geocoding), Start Run "
        "Session, Track Location in Real-Time, View Movement Path, Detect Closed Loop "
        "(automated), Claim Territory (automated), Stop Run Session, Save Run to Database, "
        "View Dashboard (daily stats, weekly charts, goals), View Global Leaderboard, View "
        "Mohalla Wars Leaderboard, Track Hydration (add/remove water glasses), Play Mental "
        "Math Game, View Wellness Tips, View Profile & Rank, View Run History, Toggle Dev "
        "Mode, Simulate Movement, and Sign Out.")

# 4.4 Sequence
idx = find("A sequence diagram shows the sequence of messages passed between objects")
if idx >= 0:
    set_text(paras[idx],
        "A sequence diagram shows the sequence of messages passed between objects over time. "
        "The primary flows include: (1) Authentication Flow: User opens app \u2192 ClerkProvider "
        "checks session \u2192 If not signed in: AuthNavigator shows SignIn/SignUp \u2192 User "
        "authenticates via Clerk \u2192 ConvexProviderWithClerk establishes authenticated "
        "connection \u2192 App checks for user profile \u2192 If new: MohallaSelectScreen detects "
        "location via reverse geocoding \u2192 User confirms mohalla \u2192 createUser mutation "
        "saves profile. (2) Territory Claiming Flow: Runner presses Start Run \u2192 HomeScreen "
        "calls useLocationTracker.startTracking() \u2192 expo-location provides GPS updates \u2192 "
        "path accumulates with live distance calculation \u2192 Runner presses Stop Run \u2192 "
        "computePathDistance() and estimateCalories() calculate metrics \u2192 "
        "findClosedLoops() processes the path via Turf.js \u2192 saveRun mutation saves run, "
        "territories, updates user stats, mohalla aggregates, and daily log \u2192 new "
        "territories render on the map with per-user coloring.")

# 4.5 Activity
idx = find("Activity diagram models the flow from one activity to another")
if idx >= 0:
    set_text(paras[idx],
        "Activity diagram models the flow from one activity to another. The StrideX activity "
        "flow: User opens app \u2192 Clerk checks authentication state \u2192 If not signed in: "
        "show auth screens (Sign In / Sign Up) \u2192 After auth: check if user profile exists "
        "in Convex \u2192 If new user: show MohallaSelectScreen (detect location, select mohalla, "
        "create profile) \u2192 Load main app with bottom tab navigation \u2192 User can navigate "
        "between Map, Dashboard, Leaderboard, Wellness, Profile tabs \u2192 On Map tab: User "
        "presses Start Run \u2192 App requests GPS permission \u2192 Subscribe to GPS updates \u2192 "
        "For each update, append to path and render Polyline with live distance \u2192 User "
        "presses Stop Run \u2192 Compute distance and calories \u2192 Run findClosedLoops() \u2192 "
        "If loops found, filter by area \u2265 50 sqm \u2192 Save run, territories, update user "
        "stats and mohalla aggregates to Convex \u2192 Render new territories on map \u2192 "
        "Display results alert.")

# 4.6 DFDs
idx = find("The Context-Level-0 DFD shows the entire StrideX system")
if idx >= 0:
    set_text(paras[idx],
        "The Context-Level-0 DFD shows the entire StrideX system as a single process. External "
        "entities: Runner (provides GPS coordinates, commands, authentication credentials, and "
        "fitness inputs; receives map with territories, dashboard stats, leaderboard rankings, "
        "and wellness content), GPS Hardware (provides location data), Clerk Auth Service "
        "(handles authentication and provides user identity), and Convex Cloud (exchanges user "
        "profiles, mohalla data, run records, territory records, daily logs, and leaderboard "
        "computations).")

idx = find("The Level-1 DFD breaks the system into major processes")
if idx >= 0:
    set_text(paras[idx],
        "The Level-1 DFD breaks the system into major processes: Authentication & User "
        "Management, Mohalla Assignment, Location Tracking, Path Management, Loop Detection, "
        "Territory Management, Fitness Logging, Leaderboard Computation, Wellness Services, "
        "and Map Rendering, with the Convex Database (5 tables) as the central data store.")

idx = find("Expands Location Tracking and Path Management: Request Permission")
if idx >= 0:
    set_text(paras[idx],
        "Expands Location Tracking and Path Management: Request Permission \u2192 Subscribe to "
        "GPS Updates \u2192 Receive Raw Coordinates \u2192 Apply Smoothing Filter (removes points "
        "closer than 3m) \u2192 Append to Path Array \u2192 Compute Live Distance via "
        "turf.length() \u2192 Update Map Polyline and Stats Display.")


# ── CHAPTER 5 ────────────────────────────────────────────────────────

# 5.1 Overview
idx = find("StrideX utilizes Convex, a serverless real-time document database, to store")
if idx >= 0:
    set_text(paras[idx],
        "StrideX utilizes Convex, a serverless real-time document database, to store and manage "
        "all application data. Unlike traditional relational databases (MySQL, PostgreSQL), "
        "Convex stores data as JSON-like documents within defined tables. The database schema "
        "is enforced through a TypeScript schema definition file (convex/schema.ts), and all "
        "interactions with the database are performed through type-safe serverless functions "
        "(queries and mutations) defined in convex/users.ts, convex/mohallas.ts, convex/runs.ts, "
        "convex/territory.ts, convex/fitness.ts, convex/leaderboard.ts, and convex/seed.ts. "
        "Convex handles CRUD operations with real-time synchronization, meaning any data change "
        "is instantly reflected across all connected clients.")

# 5.2 intro
idx = find("The database consists of 2 tables")
if idx >= 0:
    set_text(paras[idx],
        "The database consists of 5 tables designed to handle user management, mohalla "
        "(locality) tracking, run session recording, territory claim management, and daily "
        "fitness logging.")

# Runs table description
idx = find("This table stores the details of each run session completed by a user, including the full")
if idx >= 0:
    set_text(paras[idx],
        "This table stores the details of each run session completed by a user, including the "
        "full GPS path, computed distance, duration, estimated calories burned, and timestamps. "
        "The distance field is now computed from actual path coordinates using Turf.js length(), "
        "and caloriesBurned is estimated at approximately 60 kcal per kilometer.")

# After Territory table — insert 3 new table sections
idx = find("Table 2: Territory Table Schema")
if idx >= 0:
    p = paras[idx]
    tables_text = [
        "5.2.3. Table: Users",
        ("This table stores authenticated user profiles, their mohalla affiliation, cumulative "
         "statistics (total area, distance, territories, runs), current streak, and rank title. "
         "The clerkId field links to the Clerk authentication service. The mohallaId field is a "
         "foreign key reference to the mohallas table. Cached aggregate fields (totalArea, "
         "totalDistance, totalTerritories, totalRuns) are updated atomically after each run "
         "for efficient leaderboard queries."),
        "Table 3: Users Table Schema",
        "5.2.4. Table: Mohallas",
        ("This table stores mohalla (locality/ward) records with their geographic identifiers "
         "(name, city, state), member count, and aggregate statistics. Each mohalla's totalArea "
         "and totalRuns are updated when any member completes a run, enabling efficient Mohalla "
         "Wars leaderboard computation without expensive aggregation queries."),
        "Table 4: Mohallas Table Schema",
        "5.2.5. Table: DailyLogs",
        ("This table stores per-user daily fitness metrics including distance covered, duration, "
         "estimated calories burned, water glasses consumed (manual input via hydration tracker), "
         "number of runs completed, and territories claimed. Records are upserted (created or "
         "updated) based on the composite userId + date key. The waterGlasses field is updated "
         "independently of runs via the hydration tracker on the Wellness screen."),
        "Table 5: DailyLogs Table Schema",
    ]
    current = p
    for t in tables_text:
        current = insert_paragraph_after(current, t)

# 5.3 Data Integrity — update
idx = find("Indexing: The runs table has an index on userId")
if idx >= 0:
    set_text(paras[idx],
        "Indexing: The runs table has an index on userId (by_user). The territory table has an "
        "index on ownerId (by_owner). The users table has indexes on clerkId (by_clerkId), "
        "mohallaId (by_mohalla), and totalArea (by_totalArea). The mohallas table has indexes "
        "on city (by_city) and totalArea (by_totalArea). The dailyLogs table has a composite "
        "index on userId + date (by_user_date).")

idx = find("Relationships: The runs and territory tables are logically linked")
if idx >= 0:
    set_text(paras[idx],
        "Relationships: The users table is linked to mohallas via mohallaId (many-to-one). "
        "The runs and territory tables are linked to users via userId/ownerId. The dailyLogs "
        "table is linked to users via userId with a composite key on userId + date. Territories "
        "created during a run are saved atomically within the same saveRun mutation, which also "
        "updates the user's cached stats, mohalla aggregates, and daily log in a single "
        "transactional operation.")


# ── CHAPTER 6 ────────────────────────────────────────────────────────

# 6.1 Result
idx = find("The StrideX application has been successfully developed and tested, demonstrating")
if idx >= 0:
    set_text(paras[idx],
        "The StrideX application has been successfully developed, tested, and expanded into a "
        "comprehensive fitness-gamification platform. The following functional outcomes have been "
        "achieved:")

idx = find("1. Real-Time GPS Tracking:")
if idx >= 0:
    set_text(paras[idx],
        "1. Real-Time GPS Tracking: The useLocationTracker hook successfully captures real-time "
        "GPS coordinates with high accuracy using expo-location, rendering a smooth polyline "
        "on the map that traces the user's movement path. Live distance is now computed and "
        "displayed during the run using Turf.js length().")

idx = find("3. Territory Claiming and Persistence:")
if idx >= 0:
    set_text(paras[idx],
        "3. Territory Claiming and Persistence: Detected territories are successfully saved to "
        "the Convex database via the saveRun mutation. The mutation atomically updates the "
        "user's cached statistics (totalArea, totalDistance, totalTerritories, totalRuns, "
        "streak), the user's mohalla aggregate stats, and the daily fitness log — all in a "
        "single transaction. Territories appear on the map in real-time with per-user coloring.")

idx = find("4. Developer Mode:")
if idx >= 0:
    p = paras[idx]
    results = [
        ("5. User Authentication: Clerk SDK integration with Google OAuth and email/password "
         "sign-in is fully implemented. The app detects authentication state and routes users "
         "through sign-in, sign-up (with email verification), or the main app accordingly. "
         "A dev mode fallback allows testing without Clerk configuration."),
        ("6. Mohalla Wars System: During registration, the app detects the user's locality "
         "via reverse geocoding and presents it for confirmation. Users can also manually "
         "enter their mohalla. Territory claims automatically aggregate into mohalla scores, "
         "displayed on the dedicated Mohalla Wars leaderboard tab."),
        ("7. Multi-Screen Navigation: A five-tab bottom navigation (Map, Dashboard, "
         "Leaderboard, Wellness, Profile) provides seamless access to all features. "
         "Authentication uses a separate stack navigator with Sign In and Sign Up screens."),
        ("8. Leaderboards: The Global leaderboard ranks users by total area with rank badges "
         "and mohalla affiliations. The Mohalla Wars leaderboard ranks neighborhoods by "
         "collective area with member counts, fostering locality-based competition."),
        ("9. Dashboard & Fitness Tracking: The Dashboard displays today's distance, calories "
         "burned, water intake, and streak count. A custom weekly bar chart shows 7-day "
         "distance trends. Progress bars track daily goals for distance (3 km) and "
         "hydration (8 glasses)."),
        ("10. Wellness Features: The hydration tracker allows adding/removing water glasses "
         "with visual progress indicators. The mental math mini-game presents 60-second "
         "timed arithmetic challenges with score tracking. Rotating daily wellness tips "
         "cover hydration, nutrition, stretching, sleep, and mental health."),
        ("11. Rank Progression: The six-tier rank system (Pathfinder, Strider, Trailblazer, "
         "Zamindar, Raja, Maharaja) is fully implemented. Ranks are automatically updated "
         "based on total area claimed and displayed on profiles, leaderboards, and the "
         "Dashboard with progress bars toward the next rank."),
        ("12. Demo Data: A seed script successfully populates 8 mohallas across "
         "Gandhinagar and Ahmedabad with 12 demo users, territories, and daily logs, "
         "enabling full demonstration of all features during presentation."),
    ]
    current = p
    for r in results:
        current = insert_paragraph_after(current, r)

# 6.2 Conclusion
idx = find("StrideX successfully demonstrates that gamified territory claiming")
if idx >= 0:
    set_text(paras[idx],
        "StrideX successfully demonstrates that gamified territory claiming, combined with "
        "community-based mohalla competition and comprehensive fitness tracking, can serve as "
        "a compelling incentive for outdoor physical activity. By integrating real-time GPS "
        "tracking, computational geometry algorithms, user authentication, locality-based team "
        "competition, daily fitness monitoring, and wellness features into a cohesive "
        "multi-screen application, the project creates a novel user experience where physical "
        "movement directly translates into visible, competitive, and persistent game outcomes "
        "tied to neighborhood pride.")

idx = find("The project validates several key technical achievements:")
if idx >= 0:
    set_text(paras[idx], "The project validates several key technical achievements:")

idx = find("Real-time self-intersection detection in GPS paths")
if idx >= 0:
    set_text(paras[idx],
        "Real-time self-intersection detection in GPS paths is feasible on mobile devices "
        "using Turf.js, with actual distance computation and calorie estimation.")

idx = find("real-time synchronization provides an effective backbone")
if idx >= 0:
    set_text(paras[idx],
        "Convex's real-time synchronization provides an effective backbone for shared-world "
        "multiplayer experiences with authenticated queries, atomic stat updates, and efficient "
        "leaderboard computation using cached aggregates.")

idx = find("The React Native + Expo stack delivers")
if idx >= 0:
    p = paras[idx]
    set_text(p,
        "The React Native + Expo stack, combined with Clerk authentication and React Navigation, "
        "delivers a consistent, multi-screen cross-platform experience from a single TypeScript "
        "codebase.")
    insert_paragraph_after(p,
        "The Mohalla Wars system — locality-based team competition with reverse geocoding and "
        "aggregate leaderboards — represents a novel Indian-centric contribution to the fitness "
        "gamification space, absent from all existing applications.")

idx = find("Future enhancements planned for subsequent iterations include:")
if idx >= 0:
    set_text(paras[idx], "Future enhancements planned for subsequent iterations include:")

idx = find("User authentication and profiles (replacing the hardcoded")
if idx >= 0:
    set_text(paras[idx],
        "Territory conflict resolution using geometric operations (turf.difference) to handle "
        "overlapping claims between users.")

idx = find("Territory conflict resolution (handling overlapping claims).")
if idx >= 0:
    set_text(paras[idx],
        "Offline support with sync-on-reconnect capability for uninterrupted run tracking.")

idx = find("Leaderboards and scoring systems based on total area claimed.")
if idx >= 0:
    set_text(paras[idx],
        "Scheduled push notifications for workout and hydration reminders via "
        "expo-notifications.")

idx = find("Distance-based achievements and milestones.")
if idx >= 0:
    set_text(paras[idx],
        "Social features: friend system, direct challenges, and team-based territory wars "
        "beyond mohalla competition.")

idx = find("Offline support with sync-on-reconnect capability.")
if idx >= 0:
    set_text(paras[idx],
        "Expanded fitness tracking: step counting via device pedometer, workout plans, and "
        "integration with health APIs (Google Fit / Apple Health).")

idx = find("Social features (friends, challenges, team-based territory wars).")
if idx >= 0:
    set_text(paras[idx],
        "Festival events: time-limited territory challenges tied to Indian festivals (Diwali "
        "Run, Independence Day Challenge) for seasonal engagement.")

idx = find("By bridging the gap between passive fitness tracking")
if idx >= 0:
    set_text(paras[idx],
        "By bridging the gap between passive fitness tracking and active location-based gaming, "
        "and by introducing the novel concept of mohalla-based community competition, StrideX "
        "contributes to the growing body of work demonstrating that gamification rooted in "
        "local culture and community pride is a powerful tool for promoting sustained physical "
        "activity and outdoor exploration.")


# ── CHAPTER 7 ────────────────────────────────────────────────────────

idx = find("TypeScript Documentation : https://www.typescriptlang.org/docs/")
if idx >= 0:
    p = paras[idx]
    refs = [
        "Clerk Documentation : https://clerk.com/docs",
        "React Navigation Documentation : https://reactnavigation.org/docs/getting-started",
        "Expo Notifications Documentation : https://docs.expo.dev/versions/latest/sdk/notifications/",
        "Expo Secure Store Documentation : https://docs.expo.dev/versions/latest/sdk/securestore/",
    ]
    current = p
    for r in refs:
        current = insert_paragraph_after(current, r)

idx = find("Turf Territory (Turf Game) : https://turfgame.com/")
if idx >= 0:
    p = paras[idx]
    insert_paragraph_after(p, "Intrvl (Inspiration App) : https://www.intrvl.com/")


# ── SAVE ─────────────────────────────────────────────────────────────

doc.save(DST)
print("Document updated successfully:", DST)
