import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

BASE_URL = "http://localhost:3000"
TIMEOUT = 5

logger = logging.getLogger("monster_tests")


class MonsterPage:
    # Page-level
    PAGE_TITLE = '[data-testid="app-name"]'
    ROSTER_TITLE = '[data-testid="dynamic-title"]'

    # Image picker (MonstersList)
    MONSTERS_LIST_SECTION = '[data-testid="monsters-list-section"]'
    MONSTER_LIST_TITLE = '[data-testid="monster-list-title"]'

    # Form fields — data-testid is on the MUI wrapper div; input is one level inside
    NAME_INPUT = '[data-testid="monster-name"] input'
    HP_INPUT = '[data-testid="hp-value"] input'
    ATTACK_INPUT = '[data-testid="attack-value"] input'
    DEFENSE_INPUT = '[data-testid="defense-value"] input'
    SPEED_INPUT = '[data-testid="speed-value"] input'

    CREATE_BTN = '[data-testid="btn-create-monster"]'
    ALERT = '[data-testid="alert-required-fields"]'

    # Roster (CreatedMonstersList / MonsterCardList)
    CARDS_CONTAINER = '[data-testid="cards-container"]'
    MONSTER_CARD = '[data-testid="monster-card"]'
    CARD_NAME = '[data-testid="card-monster-name"]'
    DELETE_BTN = '[data-testid="btn-delete"]'
    FAV_BTN = '[data-testid="favorite-btn"]'
    MONSTER_IMG = '[data-testid="monster-image"]'

    # Friendly names for logging, keyed by selector
    FIELD_LABELS = {
        NAME_INPUT: "Name field",
        HP_INPUT: "HP field",
        ATTACK_INPUT: "Attack field",
        DEFENSE_INPUT: "Defense field",
        SPEED_INPUT: "Speed field",
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self):
        self.driver.get(BASE_URL)

    # ── selectors ──────────────────────────────────────────────────────────────

    def select_monster_image(self, monster_id="monster-1"):
        component = f"monster image card ({monster_id})"
        try:
            card = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, f'[data-testid="{monster_id}"]'))
            )
            card.click()
            logger.info(f"[SELECT] component='{component}' -> SUCCESS")
        except Exception as exc:
            logger.error(f"[SELECT] component='{component}' -> FAILURE ({exc})")
            raise

    def fill_field(self, selector, value):
        """
        CTRL+A → DELETE → type.
        DELETE ensures onChange always fires even when the typed value matches the
        existing controlled value (e.g. typing "0" into a field already showing 0).
        """
        component = self.FIELD_LABELS.get(selector, selector)
        try:
            el = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, selector)))
            el.click()
            el.send_keys(Keys.CONTROL + "a")
            el.send_keys(Keys.DELETE)
            el.send_keys(str(value))
            logger.info(f"[INPUT] component='{component}' input='{value}' -> SUCCESS")
        except Exception as exc:
            logger.error(f"[INPUT] component='{component}' input='{value}' -> FAILURE ({exc})")
            raise

    def fill_monster_form(self, name, hp, attack, defense, speed, monster_id="monster-1"):
        self.select_monster_image(monster_id)
        self.fill_field(self.NAME_INPUT, name)
        self.fill_field(self.HP_INPUT, hp)
        self.fill_field(self.ATTACK_INPUT, attack)
        self.fill_field(self.DEFENSE_INPUT, defense)
        self.fill_field(self.SPEED_INPUT, speed)

    def click_create(self):
        component = "Create Monster button"
        try:
            btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, self.CREATE_BTN)))
            btn.click()
            logger.info(f"[CLICK] component='{component}' -> SUCCESS")
        except Exception as exc:
            logger.error(f"[CLICK] component='{component}' -> FAILURE ({exc})")
            raise

    def create_monster(self, name, hp, attack, defense, speed, monster_id="monster-1"):
        self.fill_monster_form(name, hp, attack, defense, speed, monster_id)
        self.click_create()

    # ── readers ────────────────────────────────────────────────────────────────

    def get_page_title(self):
        el = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, self.PAGE_TITLE)))
        return el.text

    def get_roster_title(self):
        el = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, self.ROSTER_TITLE)))
        return el.text

    def get_alert_text(self):
        el = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, self.ALERT)))
        return el.text

    def get_create_button(self):
        return self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, self.CREATE_BTN)))

    def get_monster_cards(self):
        return self.driver.find_elements(By.CSS_SELECTOR, self.MONSTER_CARD)

    def wait_for_card_count(self, count):
        self.wait.until(
            lambda d: len(d.find_elements(By.CSS_SELECTOR, self.MONSTER_CARD)) == count
        )
        return self.get_monster_cards()

    # ── actions ────────────────────────────────────────────────────────────────

    def delete_monster_by_name(self, name):
        component = f"Delete button (monster: {name})"
        for card in self.get_monster_cards():
            card_name_el = card.find_element(By.CSS_SELECTOR, self.CARD_NAME)
            if card_name_el.text == name:
                try:
                    card.find_element(By.CSS_SELECTOR, self.DELETE_BTN).click()
                    logger.info(f"[CLICK] component='{component}' -> SUCCESS")
                except Exception as exc:
                    logger.error(f"[CLICK] component='{component}' -> FAILURE ({exc})")
                    raise
                return
        logger.error(f"[CLICK] component='{component}' -> FAILURE (card not found)")
        raise ValueError(f"No card found with name '{name}'")

    def get_fav_button_for(self, name):
        for card in self.get_monster_cards():
            card_name_el = card.find_element(By.CSS_SELECTOR, self.CARD_NAME)
            if card_name_el.text == name:
                return card.find_element(By.CSS_SELECTOR, self.FAV_BTN)
        raise ValueError(f"No card found with name '{name}'")

    def toggle_favourite(self, name):
        component = f"Favourite button (monster: {name})"
        try:
            btn = self.get_fav_button_for(name)
            btn.click()
            logger.info(f"[CLICK] component='{component}' -> SUCCESS")
            return btn
        except Exception as exc:
            logger.error(f"[CLICK] component='{component}' -> FAILURE ({exc})")
            raise

    def get_image_picker_cards(self):
        section = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, self.MONSTERS_LIST_SECTION))
        )
        return section.find_elements(By.CSS_SELECTOR, '[data-testid^="monster-"]')
