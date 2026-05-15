from pytest_bdd import scenarios, given, when, then
from pages.wait_page import WaitsPage

scenarios("../features/wait.feature")


@given("user opens wait demo page")
def open_wait_demo_page(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")


@when("user clicks add textbox1 button")
def click_start_button(driver):
    global result

    wait_page = WaitsPage(driver)
    result = wait_page.click_start_button()


@then("textbox1 should appear")
def verify_text_appears():
    assert result