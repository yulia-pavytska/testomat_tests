import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()

LOGIN_URL=f"{os.getenv("BASE_APP_URL")}/users/sign_in"
EMAIL=os.getenv("EMAIL")
PASSWORD=os.getenv("PASSWORD")


# TESTS
def test_login_with_invalid_creds(page: Page, configs: dict):
    open_home_page(page)

    expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()

    page.get_by_text("Log in", exact=True).click()

    login_user(page, configs["email"], "rH8ndN4ge7dgV2_invalid")
    #page.get_by_role("textbox", name="name@email.com")
    page.locator("#content-desktop #user_email").fill("pavitskaya0@gmail.com")
    page.locator("#content-desktop #user_password").fill("pavitskaya0")
    page.get_by_role("button", name="Sign in").click()

    expect(page.locator("#content-desktop").get_by_text("Invalid Email or password.")).to_be_visible()
    expect(page.locator("#content-desktop .common-flash-info")).to_have_text("Invalid email or password.")


def test_login_success(page: Page, configs: dict):
    page.goto(configs["login_url"])
    login_user(page, configs["email"], configs["password"])

    expect(page.get_by_role("searchbox", name="Search")).to_be_visible()


def test_search_input_should_accept_text(page: Page, configs: dict):
    page.goto(configs["login_url"])
    login_user(page, configs["email"], configs["password"])

    search_box = page.get_by_role("searchbox", name="Search")
    expect(search_box).to_be_visible()

    search_text = "test project"
    search_box.fill(search_text)


def test_search_project_in_company(page: Page, configs: dict):
    page.goto(configs["login_url"])
    login_user(page, configs["email"], configs["password"])

    target_project = "python manufacture"

    search_for_project(page, target_project)

    expect(page.get_by_role("heading", name=target_project)).to_be_hidden()


def test_should_be_possible_to_open_free_projects(page: Page, configs: dict):
    page.goto(configs["login_url"])
    login_user(page, configs["email"], configs["password"])
    change_company_id(page)

    target_project = "python manufacture"
    search_for_project(page, target_project)
    expect(page.get_by_role("heading", name=target_project)).to_be_visible()

    expect(page.get_by_text("You have not created any projects yet")).to_be_hidden(timeout=10000)


# FUNCTIONS
def search_for_project(page: Page, target_project: str):
    expect(page.get_by_role("searchbox", name="Search")).to_be_visible()
    page.locator("#content-desktop #search").fill(target_project)


def open_home_page(page: Page):
    page.goto(os.getenv("BASE_URL"))


def change_company_id(page: Page):
    page.locator("#company_id").click()
    page.locator("#company_id").select_option("Free Projects")


def login_user(page: Page, email: str, password: str):
    page.locator("#content-desktop #user_email").fill(email)
    page.locator("#content-desktop #user_password").fill(password)
    page.get_by_role("button", name="Sign in").click()
