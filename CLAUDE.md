# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

A small React + TypeScript app ("create-monster-react") for creating monsters from a fixed catalog of images and stat values, then displaying them as cards in a "battle roster". This is a QA automation assessment repo — the app itself is intentionally simple, and the interesting work is around testing it (unit tests with Jest/RTL, and Cypress E2E).

## Commands

- `npm start` / `npm run dev` — run the CRA dev server (http://localhost:3000)
- `npm run build` — production build
- `npm test` — run Jest/RTL unit tests in watch mode (via `react-scripts test`)
  - Run a single spec file: `npm test -- src/components/form-create-monster/CreateMonsterForm.spec.tsx`
  - Run non-interactively (CI mode): `CI=true npm test`
- `npm run cypress:open` — open the Cypress runner (no `cypress/` config exists yet in this repo — it needs to be scaffolded before E2E specs can run)

Node/npm are version-pinned via `engines`: node `>=16.10.0 <17.0.0`, npm `>=7.0.0 <9.0.0`.

## Architecture

### Data flow

`src/index.tsx` → `App.tsx` → `pages/create-monsters/CreateMonsters.tsx`, which owns all top-level state via `useState` (no Redux, despite `@reduxjs/toolkit` being a listed dependency — it is unused):

- `monsterInfo` — the most recently created monster
- `createdMonsters` — the array rendered as the "roster"

State flows down through props/callbacks only:

- `CreateMonsterForm` (`src/components/form-create-monster/`) — the creation form. Internally renders `MonstersList` (image picker) and emits a completed `Monster` via `getMonsterInfo` callback when "Create Monster" is clicked.
- `MonstersList` (`src/components/monsters-list/`) — renders the static catalog from `src/data/monsters.ts` as selectable image cards; reports the selected `imageUrl` back up via `getMonsterImg`.
- `CreatedMonstersList` (`src/components/created-monsters/`) → `MonsterCardList` (`src/components/monster-card/`) — renders each created monster as a stat card with a favorite toggle and delete button (`onDelete` bubbles back to `CreateMonsters` to remove from `createdMonsters`).

### Form validation (`CreateMonsterForm.tsx`)

- `name` is free text; `hp`, `attack`, `defense`, `speed` must be integers in the range 1–100 (validated on change via regex + range check, sets `error.invalid`).
- On submit, all five fields are required (`error.empty` if any are falsy/zero).
- The "Create Monster" button is disabled while `error.empty || error.invalid` is true.
- A `uuid` (v4) is generated for `monsterInfo.id` on submit.

### Models, constants, data

- `src/models/interfaces/monster.interface.ts` — the `Monster` shape (`id, name, attack, defense, hp, speed, imageUrl`) used everywhere.
- `src/data/monsters.ts` — static catalog of 5 selectable monster templates (image + stats), used to populate `MonstersList`.
- `src/constants/colors.ts` — shared color palette consumed by all `*.styled.tsx` files.
- `src/constants/data-testids.tsx` — **central registry of `data-testid` values**, grouped by component (`MonsterCardTestIds`, `CreatedMonsterFormTestIds`, `MonstersListTestIds`, `CreateMonstersTestIds`). Existing Jest specs and any new Cypress specs should reference these constants rather than hardcoding test IDs. Note some components (e.g. `MonsterCardList`, `CreatedMonstersList`) still use ad-hoc string literals for `data-testid` instead of this registry.
- `src/constants/env.ts` — defines `API_URL` (`http://localhost:3001`), and `db.json` + the `json-server` dev dependency exist for a mock API, but nothing in `src/` currently calls `API_URL` or fetches data — all monster data is local/static and in-memory.

### Styling

Styling uses `@emotion/styled` wrapping MUI v5 components, with one `<Component>.styled.tsx` file per component directory (e.g. `MonstersList.styled.tsx`, `CreateMonsterForm.styled.tsx`). Colors always come from `src/constants/colors.ts`.

### Testing conventions

- Unit/component tests are Jest + React Testing Library, colocated as `*.spec.tsx` next to the component they test (e.g. `CreateMonsterForm.spec.tsx`, `MonstersList.spec.tsx`, `CreateMonsters.spec.tsx`).
- Tests query elements via `screen.getByTestId(...)` using the constants from `src/constants/data-testids.tsx` wherever possible.
- `src/setupTests.ts` wires up `@testing-library/jest-dom`.
- Coverage excludes `src/index.tsx`, `src/App.tsx`, `src/App.styled.tsx` (see `jest.coveragePathIgnorePatterns` in `package.json`).
