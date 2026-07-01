# Monster App — Test Scenarios

Generated from `monster-domain` skill (business-rules.md, user-flows.md, ui-selectors.md) and a review of `src/`.
Covers the full application: image selection, monster creation form, stat validation, roster display, favorites, and delete.

---

## Image Selection (`MonstersList`)

### TC-001: Image Selection - Select a catalog image and create a monster
- **Thinking Strategy**: Normal User
- Priority: High
- Preconditions: App loaded, no monsters created yet
- **Steps**:
  1. Click one of the 5 catalog monster cards
  2. Fill in Name, HP, Attack, Defense, Speed with valid values (1-100)
  3. Click "Create Monster"
- **Expected Result**: Monster is created with the selected `imageUrl`; card in roster shows the chosen image
- Business Rule: User Journey - "User selects the monster type from the cards"
- Suggested Layer: UI

### TC-002: Image Selection - Deselect image by clicking it twice
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Click a catalog monster card (becomes selected/highlighted)
  2. Click the same card again
  3. Fill remaining fields and submit
- **Expected Result**: Card is visually deselected; `monsterImg` reverts to `null`, so the created monster is submitted with no `imageUrl`/broken image — no validation blocks this
- Business Rule: Discovered code behavior — `imageUrl` is never included in the "all fields required" check in `CreateMonsterForm.handleCreateMonsterClick`
- Suggested Layer: UI

### TC-003: Image Selection - Switch between catalog images before submitting
- **Thinking Strategy**: Tester
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Click "Dead Unicorn" image
  2. Click "Red Dragon" image (without deselecting the first)
  3. Submit the form
- **Expected Result**: Only the most recently clicked image (Red Dragon) is applied; only one card is shown as selected at a time
- Business Rule: User Journey - "User selects the monster type from the cards"
- Suggested Layer: UI

### TC-004: Image Selection - Create monster without ever selecting an image
- **Thinking Strategy**: Developer
- Priority: High
- Preconditions: App loaded, fresh form
- **Steps**:
  1. Without clicking any catalog image, fill in Name/HP/Attack/Defense/Speed with valid values
  2. Click "Create Monster"
- **Expected Result**: Form does NOT block submission — monster is created with `imageUrl: ''`, rendering a broken image in the roster card. This is a validation gap since only name/hp/attack/defense/speed are checked for emptiness.
- Business Rule: Discovered code behavior — required-field check in `handleCreateMonsterClick` omits `imageUrl`
- Suggested Layer: UI

### TC-005: Image Selection - Keyboard/screen-reader access to image picker
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Using Tab key only (no mouse), attempt to focus and select a catalog monster card
- **Expected Result**: Cards are plain `div` elements with only an `onClick` handler — no `tabIndex`/`role="button"`/keyboard handler — so they are likely unreachable/unactivatable via keyboard, which is an accessibility defect
- Business Rule: Discovered code behavior — `MonsterCard` in `MonstersList.tsx` has no keyboard affordance
- Suggested Layer: UI

---

## Monster Name Field

### TC-006: Name - Create monster with a typical name
- **Thinking Strategy**: Normal User
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Type "Iron Wolf" into the Name field
  2. Fill remaining required fields with valid values, select an image, submit
- **Expected Result**: Monster is created and displayed with name "Iron Wolf" in the roster card
- Business Rule: User Journey - "User Types the Name"
- Suggested Layer: UI

### TC-007: Name - Whitespace-only name bypasses required validation
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Type a single space `" "` into the Name field
  2. Fill remaining fields validly, select an image, submit
- **Expected Result**: `!monsterInfo.name` is `false` for `" "` (truthy string), so the monster is created with a blank-looking name — no trimming/whitespace validation exists
- Business Rule: Discovered code behavior — `handleCreateMonsterClick` only does a falsy check on `name`
- Suggested Layer: UI

### TC-008: Name - No maximum length enforced
- **Thinking Strategy**: Tester
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Type a 500+ character string into the Name field
  2. Fill remaining fields validly, select an image, submit
- **Expected Result**: Monster is created with the full-length name per business rules ("No limit on Monster Name length"); verify the card layout does not visually break/overflow the page
- Business Rule: Business rule — "No limit on Monster Name length"
- Suggested Layer: UI

### TC-009: Name - Duplicate monster names allowed
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Create a monster named "Iron Wolf"
  2. Create a second, different monster also named "Iron Wolf" (different stats/image)
- **Expected Result**: Both monsters appear in the roster as separate cards; no error or merge occurs
- Business Rule: Business rule — "No duplicate name prevention"
- Suggested Layer: UI

### TC-010: Name - HTML/script injection is rendered as inert text
- **Thinking Strategy**: Malicious Actor
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Type `<script>alert(1)</script>` (or `<img src=x onerror=alert(1)>`) into the Name field
  2. Fill remaining fields validly, select an image, submit
- **Expected Result**: React escapes the string by default; the literal text is shown on the card (in title, `card-monster-name`, and the image `alt`/`title`/`aria-label` attributes), no script executes
- Business Rule: Discovered code behavior — verifies React's default XSS protection holds for the one fully free-text field in the app
- Suggested Layer: Security

### TC-011: Name - Very large paste used as a client-side rendering stress test
- **Thinking Strategy**: Malicious Actor
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Paste a 50,000+ character string into the Name field
  2. Submit the form with otherwise valid data
- **Expected Result**: App remains responsive; no crash. Since there is no length cap, repeating this across many created monsters could degrade rendering performance (DOM bloat) — flag as a potential client-side DoS vector if abused at scale
- Business Rule: Discovered code behavior — no max-length guard on `name`
- Suggested Layer: Security

---

## Stat Fields (HP / Attack / Defense / Speed)

### TC-012: Stats - Valid boundary values 1 and 100 are accepted
- **Thinking Strategy**: Tester
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Enter `1` in HP, `100` in Attack, `1` in Defense, `100` in Speed
  2. Fill Name, select an image, submit
- **Expected Result**: No "invalid number" error; monster created with the exact boundary values; progress bars render at 1% and 100%
- Business Rule: Business rule — "HP, strength, defense and speed must be an integer from 1 to 100"
- Suggested Layer: UI

### TC-013: Stats - Value of 0 is rejected
- **Thinking Strategy**: Tester
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Type `0` into the HP field
- **Expected Result**: "Please enter a valid number" alert appears (`Number(value) <= 0` triggers `error.invalid`); `monsterInfo.hp` is not updated to 0
- Business Rule: Business rule — stat range is 1-100 inclusive
- Suggested Layer: UI

### TC-014: Stats - Value of 101 is rejected
- **Thinking Strategy**: Tester
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Type `101` into the Attack field
- **Expected Result**: "Please enter a valid number" alert appears; field value not committed to state
- Business Rule: Business rule — stat range is 1-100 inclusive
- Suggested Layer: UI

### TC-015: Stats - Decimal values are rejected
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Type `55.5` into the Defense field
- **Expected Result**: Regex `/^\d+$/` fails (no decimal point allowed), "Please enter a valid number" alert shown, state unchanged
- Business Rule: Business rule — stats "must be an integer"
- Suggested Layer: UI

### TC-016: Stats - Negative values are rejected
- **Thinking Strategy**: Malicious Actor
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Type `-10` into the Speed field
- **Expected Result**: Regex rejects the leading `-`; invalid-number error shown; no negative stat is ever stored or rendered (would otherwise break the MUI `ProgressBar` which expects 0-100)
- Business Rule: Business rule — stats "must be an integer from 1 to 100"
- Suggested Layer: Security

### TC-017: Stats - Non-numeric characters are rejected and field doesn't silently accept text
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Type `abc` into the HP field
- **Expected Result**: Invalid-number alert shown; since the controlled input only re-renders from `monsterInfo.hp` (unchanged), the field should not display "abc"
- Business Rule: Discovered code behavior — controlled `TextField` only reflects committed (valid) state
- Suggested Layer: UI

### TC-018: Stats - Leading zeros are silently normalized
- **Thinking Strategy**: Developer
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Type `007` into the Speed field
- **Expected Result**: Regex passes (all digits), `Number("007")` = `7` is stored; the field visually changes from "007" to "7" as React re-renders from state — verify there's no jarring flicker/cursor-jump and that the final submitted value is `7`
- Business Rule: Discovered code behavior — `Number(event.target.value)` coercion in `handdleInputChange`
- Suggested Layer: UI

### TC-019: Stats - Extremely large numeric strings are still correctly rejected
- **Thinking Strategy**: Malicious Actor
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Paste `99999999999999999999999999` into the Attack field
- **Expected Result**: All-digit regex passes, but `Number(value) > 100` is still `true` (no precision-loss bypass), so the invalid-number error correctly fires
- Business Rule: Business rule — stat upper bound of 100
- Suggested Layer: Security

### TC-020: Stats - Stale-closure bug can show both error alerts inconsistently
- **Thinking Strategy**: Developer
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Submit the form empty to trigger `error.empty = true` ("All fields are required")
  2. Without filling Name, type an invalid value (e.g. `0`) into HP
- **Expected Result**: `handdleInputChange` first calls `setError({empty:false, invalid:false})` then, inside the `if` branch, calls `setError({...error, invalid:true})` using the *stale* `error` closure from before the reset — so the resulting state can end up as `{empty:true, invalid:true}` instead of `{empty:false, invalid:true}`. Verify actual rendered alert state matches expectations; if both flags are true, both alert blocks render (sharing the same `alert-required-fields` test id), which is confusing/undertested
- Business Rule: Discovered code behavior — non-functional `setError` calls relying on stale closure in `CreateMonsterForm.handdleInputChange`
- Suggested Layer: UI

### TC-021: Stats - Both error messages share one data-testid
- **Thinking Strategy**: Developer
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Trigger the "All fields are required" alert (empty submit)
  2. Separately, trigger the "Please enter a valid number" alert (invalid stat entry)
- **Expected Result**: Both alerts render with `data-testid="alert-required-fields"` — automated tests must assert on alert *text*, not just presence of the test id, to disambiguate which validation failed
- Business Rule: Discovered code behavior — per `ui-selectors.md`, "same testid, two different messages, cannot distinguish by testid alone"
- Suggested Layer: UI

---

## Required-Field Submission / Form Lifecycle

### TC-022: Submission - Happy path creates monster and resets form
- **Thinking Strategy**: Normal User
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Select an image, fill Name + all 4 stats with valid values
  2. Click "Create Monster"
- **Expected Result**: Monster appears in roster; form fields reset to initial blank/zero state for the next entry
- Business Rule: User Journey - full creation flow
- Suggested Layer: UI

### TC-023: Submission - Missing one required field blocks creation
- **Thinking Strategy**: Tester
- Priority: High
- Preconditions: App loaded
- **Steps**:
  1. Fill Name, HP, Attack, Defense (valid), leave Speed at default (0/empty)
  2. Click "Create Monster"
- **Expected Result**: "All fields are required" alert shown; no monster added to roster
- Business Rule: Business rule — "All fields are required"
- Suggested Layer: UI

### TC-024: Submission - "Create Monster" button is disabled while any error flag is set
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Trigger an invalid-number error on any stat field (e.g., type `200` in HP)
  2. Attempt to click "Create Monster" (it should be disabled)
- **Expected Result**: Button has `disabled` attribute (`error.empty || error.invalid`); click has no effect; no monster created
- Business Rule: Discovered code behavior — disabled logic on `CreateMonsterButton`
- Suggested Layer: UI

### TC-025: Submission - Correcting an invalid value clears the error and allows submission
- **Thinking Strategy**: Normal User
- Priority: Medium
- Preconditions: An invalid-number error is currently displayed
- **Steps**:
  1. Re-enter a valid value (e.g. `50`) into the field that previously had the invalid value
  2. Fill any remaining required fields, select image, click "Create Monster"
- **Expected Result**: Error alert clears once the value becomes valid; monster is created successfully
- Business Rule: Business rule — valid range 1-100
- Suggested Layer: UI

### TC-026: Submission - First-load click on an untouched, "valid-looking" form
- **Thinking Strategy**: Developer
- Priority: Medium
- Preconditions: Fresh page load, no field touched
- **Steps**:
  1. Without touching any field, immediately click "Create Monster"
- **Expected Result**: Button is enabled by default (`error` starts `{empty:false, invalid:false}`), so the click is not blocked by `disabled` — but the required-fields check inside `handleCreateMonsterClick` (all stats default to `0`, name `''`) catches it and shows "All fields are required" instead of creating a malformed monster
- Business Rule: Discovered code behavior — verifies the two independent guards (button-disabled vs. submit-time check) agree on first load
- Suggested Layer: UI

---

## Roster Display (`CreatedMonstersList`)

### TC-027: Roster - Empty-to-populated heading transition
- **Thinking Strategy**: Normal User
- Priority: Medium
- Preconditions: App freshly loaded, no monsters
- **Steps**:
  1. Verify heading reads "There are no monsters"
  2. Create one monster
- **Expected Result**: Heading updates to "Your Monsters" immediately after creation
- Business Rule: Business rule — roster heading reflects `createdMonsters.length`
- Suggested Layer: UI

### TC-028: Roster - Multiple monsters render in creation order
- **Thinking Strategy**: Normal User
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Create 3 monsters in sequence with distinct names
- **Expected Result**: All 3 appear as separate cards in the order they were created, each with correct name/stats/image
- Business Rule: Business rule — "User can create as many monsters as desired"
- Suggested Layer: UI

### TC-029: Roster - Heading reverts after deleting the last monster
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: Exactly one monster exists in the roster
- **Steps**:
  1. Delete the only monster
- **Expected Result**: Heading reverts to "There are no monsters"
- Business Rule: Discovered code behavior — heading is purely derived from `createdMonsters.length`
- Suggested Layer: UI

---

## Favorites

### TC-030: Favorites - Toggle favorite icon on
- **Thinking Strategy**: Normal User
- Priority: Medium
- Preconditions: At least one monster exists in roster
- **Steps**:
  1. Click the favorite (heart) icon on a monster card
- **Expected Result**: Icon color changes from default (`#00000099`) to red
- Business Rule: Business rule — "User can add to favorites as many monsters as desired"
- Suggested Layer: UI

### TC-031: Favorites - Toggle favorite off again
- **Thinking Strategy**: Tester
- Priority: Low
- Preconditions: A monster's favorite icon is currently red
- **Steps**:
  1. Click the favorite icon again on the same card
- **Expected Result**: Icon reverts to the default color
- Business Rule: Business rule — favoriting/unfavoriting
- Suggested Layer: UI

### TC-032: Favorites - Favorite state is purely visual, not part of the Monster model
- **Thinking Strategy**: Developer
- Priority: Medium
- Preconditions: A monster is favorited
- **Steps**:
  1. Inspect `monster.interface.ts` and the `MonsterCardList` favorite handler
  2. Favorite a monster, then trigger a re-render of its card from a parent state change unrelated to favorites (e.g., delete a different monster)
- **Expected Result**: Favorite status survives sibling re-renders (it's local `useState` per card instance keyed by mount), but is NOT persisted on the `Monster` object — there is no `favorite` field on the model, so it cannot be queried, sorted, filtered, or asserted on except by reading the icon's inline style color (an accessibility/testability gap)
- Business Rule: Discovered code behavior — favorite color is local component state in `MonsterCardList`, absent from `Monster` interface
- Suggested Layer: UI

---

## Delete

### TC-033: Delete - Remove a monster from the roster
- **Thinking Strategy**: Normal User
- Priority: High
- Preconditions: At least one monster exists
- **Steps**:
  1. Click "Delete" on a monster card
- **Expected Result**: Card is immediately removed from the roster
- Business Rule: User Journey - "User can delete... each monster created"
- Suggested Layer: UI

### TC-034: Delete - Deleting one of two same-named monsters removes the correct one
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: Two monsters with identical names but different stats exist
- **Steps**:
  1. Create "Iron Wolf" (HP 65) and "Iron Wolf" (HP 90)
  2. Delete the second "Iron Wolf" card (HP 90)
- **Expected Result**: Only the HP-90 card is removed; the HP-65 "Iron Wolf" remains — confirms deletion is keyed by `id` (uuid), not `name`
- Business Rule: Business rule — "No duplicate name prevention" combined with delete-by-id implementation
- Suggested Layer: UI

### TC-035: Delete - Rapid repeated clicks on the same delete button don't error
- **Thinking Strategy**: Tester
- Priority: Low
- Preconditions: One monster exists
- **Steps**:
  1. Double/triple-click "Delete" rapidly on the same card
- **Expected Result**: No crash or duplicate-removal error; `filter` on an already-absent id is a no-op, so the app remains stable
- Business Rule: Discovered code behavior — `deleteMonster` uses `Array.filter`, inherently idempotent
- Suggested Layer: UI

---

## Cross-Cutting Concerns

### TC-036: Persistence - Browser refresh discards all created monsters
- **Thinking Strategy**: Developer
- Priority: High
- Preconditions: One or more monsters created
- **Steps**:
  1. Create 2 monsters
  2. Refresh the browser page
- **Expected Result**: All created monsters are gone; roster heading resets to "There are no monsters" — confirms state is in-memory only (`useState` in `CreateMonsters`), no `localStorage`/backend persistence
- Business Rule: Discovered code behavior — per CLAUDE.md/skill, "all state is in-memory React useState," no API or DB wired up
- Suggested Layer: UI

### TC-037: Security - No network/API calls are made during any flow
- **Thinking Strategy**: Malicious Actor
- Priority: Low
- Preconditions: Browser DevTools Network tab open
- **Steps**:
  1. Perform full create/favorite/delete flow while monitoring the Network tab
- **Expected Result**: No XHR/fetch requests to `API_URL` (`http://localhost:3001`) or any other host occur — `env.ts`'s `API_URL` is defined but unused, confirming there's no data exfiltration surface, but also no audit trail/logging of user actions
- Business Rule: Discovered code behavior — `API_URL` exported but never imported/called anywhere in `src/`
- Suggested Layer: API

### TC-038: Security - Name rendered into `alt`/`title`/`aria-label` attributes resists attribute-breakout
- **Thinking Strategy**: Malicious Actor
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Set Name to a string designed to break out of an HTML attribute, e.g. `" onmouseover="alert(1)`
  2. Create the monster and inspect the rendered `<img>` element's `alt`, `title`, and `aria-label` attributes
- **Expected Result**: React's JSX attribute binding escapes the value as a literal attribute string; no new attribute/event handler is injected into the DOM
- Business Rule: Discovered code behavior — `MonsterCardList` interpolates `monster?.name` directly into three attributes via template literals inside JSX
- Suggested Layer: Security

### TC-039: Accessibility - Catalog image cards lack keyboard/ARIA semantics
- **Thinking Strategy**: Tester
- Priority: Medium
- Preconditions: App loaded
- **Steps**:
  1. Using a screen reader or keyboard-only navigation, attempt to discover and select a catalog image
- **Expected Result**: Cards (`div` with `onClick`) are not exposed as interactive controls to assistive tech — no `role`, `tabIndex`, or `onKeyDown` — selection is effectively mouse-only, a WCAG 2.1.1 (keyboard) violation
- Business Rule: Discovered code behavior — `MonstersList.tsx` `MonsterCard` click handler
- Suggested Layer: UI

### TC-040: Performance - Creating a large number of monsters
- **Thinking Strategy**: Developer
- Priority: Low
- Preconditions: App loaded
- **Steps**:
  1. Programmatically/rapidly create 100+ monsters via the form
- **Expected Result**: No virtualization exists on `CreatedMonstersList`'s `Grid` — verify the app remains responsive and doesn't significantly degrade with a large roster, since every monster renders a full `MonsterCardList` with 4 MUI `LinearProgress` bars
- Business Rule: Business rule — "User can create as many monsters as desired" (unbounded)
- Suggested Layer: UI
