---
name: monster-domain
description: Monsters application domain knowledge - A collection of business riles, data models, user flows, UI selectors and error scenarios. Use this knowledge to answer questions about the domain, and to generate code, tests, documentation and other artifacts.
user-invocable: false
---
# Monster Domain Knowledge

## Overview
Monster application is a full-stack web application that allows users to view, create, edit and delete monsters. It consists of a frontend built with React and a backend built with Node.js and Express. The application uses MongoDB as the database to store monster data.

## Tech Stack
- **Frontend**: React, TypeScript, Create React App, Material-UI, web-vitals
- **Backend**:  No server exists. The app is fully client-side — all state is in-memory React useState.
- **Database**: Monster data lives in a hardcoded static array in src/data/monsters.ts.
- **Authentication**: None
- **API**: None (the app is fully client-side and does not make any API calls)
- **Testing**: Jest, React Testing Library

## Architecture

CreateMonsters (page — state owner)
├── Title                          (display only)
├── CreateMonsterForm              (form + image picker)
│   ├── MonstersList               (image picker from static catalog)
│   └── [MUI TextFields × 5]      (name, hp, attack, defense, speed)
│       → "Create Monster" button → emits Monster via getMonsterInfo() callback
└── CreatedMonstersList            (roster display)
    └── MonsterCardList × N        (one card per created monster)
        ├── FavIcon                (local toggle — color only, not persisted)
        └── DeleteButton           → calls onDelete(id) → bubbles to CreateMonsters

Backend

There is no real backend. The project ships a mock API stub, currently unused:

┌──────────────────────┬─────────────────────────────────────────────────────────────────────────────────────────┐
│        Piece         │                                         Detail                                          │
├──────────────────────┼─────────────────────────────────────────────────────────────────────────────────────────┤
│ json-server          │ Dev dependency (0.17.0) — provides a REST API from a JSON file                          │
├──────────────────────┼─────────────────────────────────────────────────────────────────────────────────────────┤
│ db.json              │ Empty ({}) — would hold monster data if the API were wired up                           │
├──────────────────────┼─────────────────────────────────────────────────────────────────────────────────────────┤
│ src/constants/env.ts │ Exports API_URL = 'http://localhost:3001' — defined but never imported by any component │
└──────────────────────┴─────────────────────────────────────────────────────────────────────────────────────────┘

## Detailed Knowledge

Load these based in what the current task requires.

