"""
Flow 1 — Monster Creation (including page load and form validation).

Business rules validated:
  - All fields are required (name, hp, attack, defense, speed)
  - Monster card (image) must be selected before creating a monster
  - HP / attack / defense / speed must be integers 1-100
  - No limit on monster name length
  - Name field cannot be empty
  - No duplicate-name prevention
  - Users can create unlimited monsters
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.monster_page import MonsterPage


# ---------------------------------------------------------------------------
# Page load
# ---------------------------------------------------------------------------

class TestPageLoad:

    def test_page_title_is_correct(self, driver):
        page = MonsterPage(driver)
        page.open()
        assert page.get_page_title() == "Create your monster"

    def test_initial_roster_title_shows_empty_state(self, driver):
        page = MonsterPage(driver)
        page.open()
        assert page.get_roster_title() == "There are no monsters"

    def test_image_picker_shows_five_catalog_monsters(self, driver):
        page = MonsterPage(driver)
        page.open()
        cards = page.get_image_picker_cards()
        assert len(cards) == 5

    def test_image_picker_title_is_correct(self, driver):
        page = MonsterPage(driver)
        page.open()
        title_el = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="monster-list-title"]'))
        )
        assert title_el.text == "Select your monster's image"

    def test_create_button_is_enabled_on_load(self, driver):
        """Button starts enabled; it is only disabled when an error state is active."""
        page = MonsterPage(driver)
        page.open()
        assert page.get_create_button().is_enabled()


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------

class TestMonsterCreation:

    def test_create_monster_adds_card_to_roster(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Iron Wolf", 65, 75, 55, 60, monster_id="monster-1")

        cards = page.wait_for_card_count(1)
        card_name = cards[0].find_element(By.CSS_SELECTOR, '[data-testid="card-monster-name"]')
        assert card_name.text == "Iron Wolf"

    def test_roster_title_changes_after_first_creation(self, driver):
        page = MonsterPage(driver)
        page.open()

        assert page.get_roster_title() == "There are no monsters"
        page.create_monster("Shadow Wraith", 40, 95, 15, 85, monster_id="monster-2")

        WebDriverWait(driver, 5).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, '[data-testid="dynamic-title"]'), "Your Monsters"
            )
        )
        assert page.get_roster_title() == "Your Monsters"

    def test_created_monster_card_has_stat_bars(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Stone Golem", 90, 30, 95, 10, monster_id="monster-3")
        page.wait_for_card_count(1)

        for testid in ["card-monster-hp", "card-monster-attack", "card-monster-defense", "card-monster-speed"]:
            bar = driver.find_element(By.CSS_SELECTOR, f'[data-testid="{testid}"]')
            assert bar.is_displayed()

    def test_created_monster_has_image(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Red Dragon", 90, 90, 80, 70, monster_id="monster-3")
        page.wait_for_card_count(1)

        img = driver.find_element(By.CSS_SELECTOR, '[data-testid="monster-image"]')
        src = img.get_attribute("src")
        assert src and src.startswith("http"), f"Expected a valid image URL, got: {src}"

    def test_create_multiple_monsters(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Lava Beetle", 45, 85, 60, 30, monster_id="monster-1")
        page.create_monster("Void Serpent", 1, 100, 1, 95, monster_id="monster-2")
        page.create_monster("Thunder Yak", 100, 10, 80, 20, monster_id="monster-3")

        cards = page.wait_for_card_count(3)
        names = [
            c.find_element(By.CSS_SELECTOR, '[data-testid="card-monster-name"]').text
            for c in cards
        ]
        assert "Lava Beetle" in names
        assert "Void Serpent" in names
        assert "Thunder Yak" in names

    def test_no_duplicate_name_prevention(self, driver):
        """Creating two monsters with the same name is explicitly allowed (no deduplication)."""
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Iron Wolf", 65, 75, 55, 60, monster_id="monster-1")
        page.create_monster("Iron Wolf", 40, 50, 30, 80, monster_id="monster-2")

        assert len(page.wait_for_card_count(2)) == 2

    def test_form_resets_after_creation(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Mecha Sparrow", 25, 50, 35, 100, monster_id="monster-1")
        page.wait_for_card_count(1)

        name_input = driver.find_element(By.CSS_SELECTOR, '[data-testid="monster-name"] input')
        assert name_input.get_attribute("value") == ""


# ---------------------------------------------------------------------------
# Form validation
# ---------------------------------------------------------------------------

class TestFormValidation:

    def test_submit_without_fields_shows_required_alert(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.click_create()

        assert "All fields are required" in page.get_alert_text()

    def test_create_button_disabled_after_empty_validation(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.click_create()

        assert not page.get_create_button().is_enabled()

    def test_value_above_100_shows_invalid_alert(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.fill_field('[data-testid="hp-value"] input', "101")

        assert "Please enter a valid number" in page.get_alert_text()

    def test_value_zero_shows_invalid_alert(self, driver):
        """0 is below the minimum of 1 and must be rejected."""
        page = MonsterPage(driver)
        page.open()

        page.fill_field('[data-testid="hp-value"] input', "0")

        assert "Please enter a valid number" in page.get_alert_text()

    def test_non_numeric_value_shows_invalid_alert(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.fill_field('[data-testid="hp-value"] input', "abc")

        assert "Please enter a valid number" in page.get_alert_text()

    def test_invalid_value_disables_create_button(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.fill_field('[data-testid="attack-value"] input', "999")

        assert not page.get_create_button().is_enabled()

    def test_valid_correction_clears_alert_and_re_enables_button(self, driver):
        """Typing a valid value after an invalid one must clear the error state."""
        page = MonsterPage(driver)
        page.open()

        page.fill_field('[data-testid="hp-value"] input', "0")
        assert not page.get_create_button().is_enabled()

        page.fill_field('[data-testid="hp-value"] input', "50")

        assert page.get_create_button().is_enabled()
        assert len(driver.find_elements(By.CSS_SELECTOR, '[data-testid="alert-required-fields"]')) == 0

    def test_boundary_value_1_is_accepted(self, driver):
        """Minimum valid value for stat fields is 1."""
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Void Serpent", 1, 1, 1, 1, monster_id="monster-1")

        assert len(page.wait_for_card_count(1)) == 1

    def test_boundary_value_100_is_accepted(self, driver):
        """Maximum valid value for stat fields is 100."""
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Thunder Yak", 100, 100, 100, 100, monster_id="monster-1")

        assert len(page.wait_for_card_count(1)) == 1

    def test_submit_without_image_shows_required_alert(self, driver):
        """Submitting with all text fields filled but no image card selected must show the required-fields alert."""
        page = MonsterPage(driver)
        page.open()

        page.fill_field(MonsterPage.NAME_INPUT, "No Image Monster")
        page.fill_field(MonsterPage.HP_INPUT, "50")
        page.fill_field(MonsterPage.ATTACK_INPUT, "50")
        page.fill_field(MonsterPage.DEFENSE_INPUT, "50")
        page.fill_field(MonsterPage.SPEED_INPUT, "50")
        page.click_create()

        assert "All fields are required" in page.get_alert_text()

    def test_create_button_disabled_when_no_image_selected(self, driver):
        """Create button must be disabled after submitting without selecting an image card."""
        page = MonsterPage(driver)
        page.open()

        page.fill_field(MonsterPage.NAME_INPUT, "No Image Monster")
        page.fill_field(MonsterPage.HP_INPUT, "50")
        page.fill_field(MonsterPage.ATTACK_INPUT, "50")
        page.fill_field(MonsterPage.DEFENSE_INPUT, "50")
        page.fill_field(MonsterPage.SPEED_INPUT, "50")
        page.click_create()

        assert not page.get_create_button().is_enabled()

    def test_submit_with_empty_name_shows_required_alert(self, driver):
        """Name field cannot be empty — submitting without a name must show the required-fields alert."""
        page = MonsterPage(driver)
        page.open()

        page.select_monster_image("monster-1")
        page.fill_field(MonsterPage.HP_INPUT, "50")
        page.fill_field(MonsterPage.ATTACK_INPUT, "50")
        page.fill_field(MonsterPage.DEFENSE_INPUT, "50")
        page.fill_field(MonsterPage.SPEED_INPUT, "50")
        page.click_create()

        assert "All fields are required" in page.get_alert_text()
