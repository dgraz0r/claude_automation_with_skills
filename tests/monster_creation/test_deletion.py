"""
Flow 2 — Monster Deletion.

Business rules validated:
  - Deleting the only monster empties the roster and reverts the title
  - Deleting one monster from a roster of several leaves the others intact
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.monster_page import MonsterPage


class TestMonsterDeletion:

    def test_delete_only_monster_empties_roster(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Crimson Hawk", 35, 60, 25, 100, monster_id="monster-4")
        page.wait_for_card_count(1)

        page.delete_monster_by_name("Crimson Hawk")

        WebDriverWait(driver, 5).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, '[data-testid="dynamic-title"]'), "There are no monsters"
            )
        )
        assert len(page.get_monster_cards()) == 0

    def test_delete_one_of_several_leaves_others(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Mecha Sparrow", 25, 50, 35, 100, monster_id="monster-1")
        page.create_monster("Toxic Slime", 80, 20, 70, 5, monster_id="monster-2")
        page.wait_for_card_count(2)

        page.delete_monster_by_name("Mecha Sparrow")

        cards = page.wait_for_card_count(1)
        remaining = cards[0].find_element(By.CSS_SELECTOR, '[data-testid="card-monster-name"]').text
        assert remaining == "Toxic Slime"

    def test_deleted_monster_roster_title_reverts(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Frost Tiger", 55, 70, 50, 75, monster_id="monster-5")
        page.wait_for_card_count(1)
        assert page.get_roster_title() == "Your Monsters"

        page.delete_monster_by_name("Frost Tiger")

        WebDriverWait(driver, 5).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, '[data-testid="dynamic-title"]'), "There are no monsters"
            )
        )
        assert page.get_roster_title() == "There are no monsters"
