# Monster page UI Selectors Reference

This reference documents data-testid values used across the Monster app, organized by component.

## Page - CreateMonsters.tsx (CreateMonstersTestIds)
- title -> app-name -- Page title ("Create your monster")
- monstersTitle -> dynamic-title -- Roster heading ("There are no monsters" / "Your Monsters")
- (literal) -> monster-form -- CreateMonsterForm wrapper

## Form - CreateMonsterForm.tsx (CreatedMonsterFormTestIds)
- alert -> alert-required-fields -- Error alert, used for both "All fields are required" and "Please enter a valid number" (same testid, two different messages, cannot distinguish by testid alone)
- name -> monster-name -- Name TextField
- hp -> hp-value -- HP TextField (1-100)
- attack -> attack-value -- Attack TextField (1-100)
- defense -> defense-value -- Defense TextField (1-100)
- speed -> speed-value -- Speed TextField (1-100)
- createMonsterBtn -> btn-create-monster -- "Create Monster" button
- createMonsterBtnDisabled -> btn-create-monster-disabled -- Defined but unused; disabled state is rendered via the disabled prop on createMonsterBtn, not a separate testid

## Image picker - MonstersList.tsx (MonstersListTestIds)
- listTitle -> monster-list-title -- List title ("Select your monster's image" / "No available monsters")
- section -> monsters-list-section -- Container MonstersSection
- (none, uses monster.id) -> dynamic, e.g. 1, 2, 3... -- Each selectable monster card; testid is the catalog monster's id, not a static constant

## Monster card - MonsterCardList.tsx (MonsterCardTestIds + ad-hoc literals)
- favBtn -> favorite-btn -- Favorite (heart) icon
- monsterImg -> monster-image -- Monster image
- deleteBtn -> btn-delete -- Delete button
- (literal) -> monster-card -- Card container
- (literal) -> card-monster-name -- Monster name title
- (literal) -> card-monster-hp -- HP progress bar
- (literal) -> card-monster-attack -- Attack progress bar
- (literal) -> card-monster-defense -- Defense progress bar
- (literal) -> card-monster-speed -- Speed progress bar

## Created monsters list - CreatedMonstersList.tsx
- (literal, no constant) -> cards-container -- Grid wrapping all monster cards

Note: per CLAUDE.md, MonsterCardList and CreatedMonstersList use hardcoded string literals instead of the data-testids.tsx registry; worth flagging if normalizing test IDs is in scope.
