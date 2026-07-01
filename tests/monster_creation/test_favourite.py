"""
Flow 3 — Monster Favourite.

Business rules validated:
  - Favourite toggle is local / visual only (not persisted)
  - Toggling favourite changes the icon to red
  - Toggling again reverts to the unfavourited color
  - Each card's favourite state is independent
"""

from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.monster_page import MonsterPage


class TestMonsterFavourite:

    def test_favourite_toggle_changes_icon_to_red(self, driver):
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Iron Wolf", 65, 75, 55, 60, monster_id="monster-1")
        page.wait_for_card_count(1)

        initial_color = page.get_fav_button_for("Iron Wolf").value_of_css_property("color")

        page.toggle_favourite("Iron Wolf")

        WebDriverWait(driver, 5).until(
            lambda d: page.get_fav_button_for("Iron Wolf").value_of_css_property("color") != initial_color
        )
        new_color = page.get_fav_button_for("Iron Wolf").value_of_css_property("color")
        assert "255, 0, 0" in new_color, f"Expected red color, got: {new_color}"

    def test_favourite_toggle_is_reversible(self, driver):
        """Clicking favourite twice returns the icon to its original (unfavourited) color."""
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Shadow Wraith", 40, 95, 15, 85, monster_id="monster-2")
        page.wait_for_card_count(1)

        initial_color = page.get_fav_button_for("Shadow Wraith").value_of_css_property("color")

        page.toggle_favourite("Shadow Wraith")  # favourite
        WebDriverWait(driver, 5).until(
            lambda d: page.get_fav_button_for("Shadow Wraith").value_of_css_property("color") != initial_color
        )

        page.toggle_favourite("Shadow Wraith")  # un-favourite
        WebDriverWait(driver, 5).until(
            lambda d: page.get_fav_button_for("Shadow Wraith").value_of_css_property("color") == initial_color
        )

        final_color = page.get_fav_button_for("Shadow Wraith").value_of_css_property("color")
        assert final_color == initial_color

    def test_favourite_multiple_monsters_independently(self, driver):
        """Each card's favourite state is independent."""
        page = MonsterPage(driver)
        page.open()

        page.create_monster("Iron Wolf", 65, 75, 55, 60, monster_id="monster-1")
        page.create_monster("Lava Beetle", 45, 85, 60, 30, monster_id="monster-2")
        page.wait_for_card_count(2)

        initial_beetle_color = page.get_fav_button_for("Lava Beetle").value_of_css_property("color")

        page.toggle_favourite("Iron Wolf")  # only favourite the wolf

        WebDriverWait(driver, 5).until(
            lambda d: "255, 0, 0" in page.get_fav_button_for("Iron Wolf").value_of_css_property("color")
        )

        # Beetle should be unchanged
        assert page.get_fav_button_for("Lava Beetle").value_of_css_property("color") == initial_beetle_color
