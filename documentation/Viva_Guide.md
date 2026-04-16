# StrideX Viva Guide for Sneha

Based on `StrideX_Project_Report - back pages (updated).pdf`

## 1. Project In Simple Words

StrideX is a fitness + game mobile app.

- A user walks or runs in the real world.
- The app tracks the GPS path live.
- If the path makes a closed loop, that area becomes a territory.
- That territory is saved in the database and shown on the map.
- The user also gets fitness data like distance, calories, and run history.
- The app adds a team angle called **Mohalla Wars**.
- In Mohalla Wars, each user belongs to a locality, and their territory adds to that locality's score.

## 2. Full Story From Start To Finish

### Step 1: User opens the app

- The app starts with React Native + Expo.
- Clerk checks whether the user is signed in.
- If not signed in, the app shows Sign In / Sign Up screens.

### Step 2: User signs in

- Authentication is handled by Clerk.
- The app supports Google OAuth and email/password sign-in.
- Tokens are stored securely using `expo-secure-store`.

### Step 3: User selects mohalla

- For a new user, the app asks for mohalla selection.
- The app uses GPS + reverse geocoding to detect the user's locality.
- The user can confirm that locality or enter it manually.
- Then the app creates the user profile and links it to a mohalla.

### Step 4: Main app opens

The app has 5 main tabs:

- Map
- Dashboard
- Leaderboard
- Wellness
- Profile

### Step 5: User starts a run

- On the Map screen, the user taps Start Run.
- `expo-location` starts live GPS tracking.
- The path is drawn on the map as a polyline.
- Distance keeps increasing during the run.

### Step 6: User stops the run

- The app takes the full path.
- Turf.js checks whether the path has formed a closed loop.
- If yes, the app creates a polygon from that loop.
- The app then calculates distance, calories, territory area, and the center point.

### Step 7: Backend saves everything

- The frontend calls the main backend mutation: `saveRun`.
- Convex saves the run.
- Convex saves the claimed territory.
- Convex updates the user's totals.
- Convex updates the mohalla totals.
- Convex updates the daily fitness log.

### Step 8: UI updates automatically

- Convex is real-time.
- So map data, leaderboard data, dashboard stats, and profile stats update automatically.

## 3. Main Features In One-Line Form

- **Territory Claiming:** claim map area by making a closed loop while running.
- **Real-Time Tracking:** GPS path is tracked and shown live.
- **Mohalla Wars:** localities compete by total territory claimed.
- **Dashboard:** shows daily stats, weekly charts, and goals.
- **Leaderboard:** shows global ranking and mohalla ranking.
- **Wellness:** hydration tracking, mental math game, wellness tips, reminders.
- **Profile:** shows rank, area, distance, runs, and run history.
- **Dev Mode:** test the app using a draggable marker instead of real movement.

## 4. Backend In Very Simple Language

- This project does not use a traditional backend like Express + MySQL.
- The backend is **Convex**.
- Convex gives us the database, server-side functions, schema validation, and real-time sync.

Two key ideas:

- **Query** = read data
- **Mutation** = write/update data

Main backend files:

- `convex/users.ts`
- `convex/mohallas.ts`
- `convex/runs.ts`
- `convex/territory.ts`
- `convex/fitness.ts`
- `convex/leaderboard.ts`
- `convex/seed.ts`

## 5. Database Type

- Database type: **Convex real-time document database**
- It is a **non-relational / document-based database**
- But we can still explain it in viva in table form

Why this database fits the project:

- GPS path is stored as arrays of coordinates.
- Territory polygons are also nested coordinate arrays.
- Real-time updates are needed.
- Leaderboards and map changes should reflect instantly.

## 6. Database Schema Overview

The latest report uses **5 tables**:

1. `users`
2. `mohallas`
3. `runs`
4. `territory`
5. `dailyLogs`

Safe viva line:

"We used a 5-table Convex schema to manage user accounts, locality grouping, run history, claimed territories, and daily fitness summaries."

## 7. Important Tables

### 1. `users`

Purpose:

- stores one record for each user

Important fields:

- `clerkId`
- `name`
- `email`
- `mohallaId`
- `totalArea`
- `totalDistance`

Simple meaning:

- This is the main profile table.
- It stores who the user is and the user's summary totals.

Why it matters:

- Used for profile, ranking, and aggregate stats.

### 2. `mohallas`

Purpose:

- stores locality or neighborhood information

Important fields:

- `name`
- `city`
- `state`
- `memberCount`
- `totalArea`
- `totalRuns`

Simple meaning:

- This table supports Mohalla Wars.
- Every user belongs to one mohalla.

Why it matters:

- Used for locality-based team competition.

### 3. `runs`

Purpose:

- stores each completed run session

Important fields:

- `userId`
- `path`
- `distance`
- `startTime`
- `endTime`

Report note:

- distance is computed from actual path coordinates using Turf.js
- calories are estimated from distance

Simple meaning:

- One row = one run.

Why it matters:

- This is the run history table.

### 4. `territory`

Purpose:

- stores every claimed territory

Important fields:

- `coordinates`
- `center`
- `area`
- `ownerId`
- `claimedAt`

Simple meaning:

- One row = one polygon on the map.

Why it matters:

- This is the core gameplay table.

### 5. `dailyLogs`

Purpose:

- stores day-wise fitness summary for each user

Important fields from the report/features:

- `userId`
- `date`
- `distance`
- `duration`
- `caloriesBurned`
- `runsCompleted`
- `territoriesClaimed`
- `waterGlasses`

Simple meaning:

- One row = one user's daily summary.

Why it matters:

- Used for Dashboard, hydration tracking, and daily goal progress.

## 8. Relationships Between Tables

- One `mohalla` has many `users`
- One `user` has many `runs`
- One `user` has many `territory` records
- One `user` has many `dailyLogs`
- `users.mohallaId` links user to mohalla
- `runs.userId` links run to user
- `territory.ownerId` links territory to user
- `dailyLogs.userId` links daily record to user

Safe viva line:

"The schema follows a simple one-to-many design: mohalla to users, and user to runs, territory, and daily logs."

## 9. Why The Schema Is Designed This Way

- `users` stores summary totals so profile and leaderboard can load fast.
- `mohallas` stores group totals so Mohalla Wars leaderboard can load fast.
- `runs` stores the raw running history.
- `territory` stores the actual claimed zones shown on the map.
- `dailyLogs` stores daily summary values for Dashboard and Wellness features.

This is a **denormalized design** in some places.

Simple meaning of denormalized:

- we store some totals in advance
- this makes read operations faster
- especially for leaderboard and dashboard screens

## 10. Data Integrity And Indexing

### Data integrity

- Convex automatically gives each document an `_id`
- Convex schema validation checks data types
- Wrong data types are rejected
- Territory creation and stat updates happen together in one main save flow

### Important indexes from the report

- `runs.by_user`
- `territory.by_owner`
- `users.by_clerkId`
- `users.by_mohalla`
- `users.by_totalArea`
- `mohallas.by_city`
- `mohallas.by_totalArea`
- `dailyLogs.by_user_date`

Why indexes matter:

- they make searching fast
- they reduce full table scans
- they help leaderboards and user-specific queries

## 11. Most Important Backend Flow

If the examiner asks, **"What happens when the user stops a run?"**, say:

1. The app stops GPS tracking.
2. It takes the full path.
3. Turf.js checks for a closed loop.
4. If a loop exists, the app calculates polygon area and center.
5. The app calculates distance and calories.
6. The frontend calls `saveRun`.
7. Convex inserts the run record.
8. Convex inserts the territory record.
9. Convex updates user totals.
10. Convex updates mohalla totals.
11. Convex updates or creates the daily log.
12. Convex sends updated data back to the app in real time.

Safe one-line answer:

"`saveRun` is the main backend mutation because it saves the run, territory, user stats, mohalla stats, and daily log together."

## 12. Main Libraries You Should Remember

### Frontend / app side

- `React Native`
- `React`
- `Expo`
- `TypeScript`
- `react-native-maps`
- `@react-navigation/native`
- `@react-navigation/bottom-tabs`
- `expo-location`
- `expo-secure-store`
- `expo-web-browser`
- `expo-notifications`

### Authentication

- `@clerk/clerk-expo`

### Backend

- `Convex`

### Geospatial / map logic

- `Turf.js`
- `Google Maps Platform`

Safe viva line:

"React Native + Expo handle the app, Clerk handles authentication, Convex handles backend and database, Turf.js handles geospatial calculations, and Google Maps handles map rendering."

## 13. Five Tabs And What Data They Need

### 1. Map

- live GPS path
- territory polygons
- run save flow

Main tables used:

- `runs`
- `territory`

### 2. Dashboard

- daily distance
- calories
- weekly chart
- hydration goal
- streak

Main tables used:

- `dailyLogs`
- `users`

### 3. Leaderboard

- global user ranking
- mohalla ranking

Main tables used:

- `users`
- `mohallas`

### 4. Wellness

- hydration tracking
- reminders
- tips

Main tables used:

- `dailyLogs`

### 5. Profile

- rank
- total territory
- total distance
- total runs
- run history

Main tables used:

- `users`
- `runs`

## 14. Mohalla Wars In Very Simple Language

Mohalla Wars is the Indian USP of the project.

- Each user belongs to one locality or mohalla.
- When a user claims territory, that area also adds to the mohalla total.
- Mohallas compete against each other on the leaderboard.

Why it is important:

- It turns solo fitness into community competition.
- It gives users neighborhood pride.
- It makes the app different from normal fitness apps.

## 15. Rank System

The rank system is based on total area claimed.

Ranks:

- Pathfinder
- Strider
- Trailblazer
- Zamindar
- Raja
- Maharaja

Simple meaning:

- more total area claimed = higher rank

Why it matters:

- gives motivation
- adds gamification
- makes leaderboard and profile more engaging

## 16. Deployment Story

- Frontend app is built with Expo
- Android and iOS builds are generated using Expo build service
- Backend is deployed on Convex
- Clerk is used for live authentication
- Google Maps API is needed for map rendering

Safe viva line:

"We use Expo for app build and deployment, Convex for backend hosting and real-time database, Clerk for auth, and Google Maps for map rendering."

## 17. Demo / Presentation Data

The report also mentions a seed script.

- `seed.ts` creates demo data
- 8 mohallas are seeded
- 12 demo users are seeded
- demo territories and daily logs are also created

Why this matters:

- It helps in presentation and testing.
- It makes leaderboard and Mohalla Wars visible even before many real users join.

## 18. Very Likely Viva Questions And Short Answers

### What is the main idea of StrideX?

A running and walking app where users claim real map territory by making closed loops.

### What is the main backend technology?

Convex.

### What type of database is used?

Convex real-time document database.

### How many tables are used?

Five: `users`, `mohallas`, `runs`, `territory`, `dailyLogs`.

### Which table is the core gameplay table?

`territory`.

### Which table stores run history?

`runs`.

### Which table stores daily fitness summary?

`dailyLogs`.

### Which table supports Mohalla Wars?

`mohallas`, together with `users`.

### Why do we need the `users` table if Clerk already exists?

Clerk handles authentication, but `users` stores app-specific data like mohalla, total area, total distance, and ranking.

### Why is Convex a good choice here?

Because it supports real-time sync, easy mutations/queries, and flexible storage for coordinate arrays and polygon data.

### How is territory detected?

The app tracks GPS points and Turf.js checks whether the path forms a closed loop.

### How is distance calculated?

From the actual GPS path using Turf.js.

### How are calories calculated?

They are estimated from distance.

### How is locality assigned?

By reverse geocoding during registration, with manual entry as backup.

### How are leaderboards made fast?

By storing aggregate totals in `users` and `mohallas`, and by using indexes.

### How is data consistency maintained?

With Convex schema validation, indexes, and a main save flow that updates related data together.

## 19. 30-Second Summary To Memorize

"StrideX is a React Native + Expo fitness game app where users claim territory by running in closed loops. Authentication is handled by Clerk, the backend and database are handled by Convex, and geospatial calculations like loop detection and area are handled by Turf.js. The system uses five tables: users, mohallas, runs, territory, and dailyLogs. A user's claimed territory updates both their own stats and their mohalla score, which powers the Mohalla Wars leaderboard."
