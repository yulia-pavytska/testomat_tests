from playwright.sync_api import Page, expect


# TESTS
def test_login_with_invalid_creds(page: Page):
    open_home_page(page)
def login_with_invalid_creds(page: Page):
    page.goto("https://testomat.io/")

    expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()

    page.get_by_text("Log in", exact=True).click()

    # page.get_by_role("textbox", name="name@email.com")
    login_user(page, "pavitskaya0@gmail.com", "rH8ndN4ge7dgV2_invalid")
    #page.get_by_role("textbox", name="name@email.com")
    page.locator("#content-desktop #user_email").fill("pavitskaya0@gmail.com")
    page.locator("#content-desktop #user_password").fill("pavitskaya0")
    page.get_by_role("button", name="Sign in").click()

    expect(page.locator("#content-desktop").get_by_text("Invalid Email or password.")).to_be_visible()
    expect(page.locator("#content-desktop .common-flash-info")).to_have_text("Invalid email or password.")


def test_login_success(page: Page):
    page.goto("https://app.testomat.io/users/sign_in")
    login_user(page, "pavitskaya0@gmail.com", "password")

    expect(page.get_by_role("searchbox", name="Search")).to_be_visible()


def test_search_input_should_accept_text(page: Page):
    page.goto("https://app.testomat.io/users/sign_in")
    login_user(page, "pavitskaya0@gmail.com", "password")

    search_box = page.get_by_role("searchbox", name="Search")
    expect(search_box).to_be_visible()

    search_text = "test project"
    search_box.fill(search_text)


def test_search_project_in_company(page: Page):
    page.goto("https://app.testomat.io/users/sign_in")
    login_user(page, "pavitskaya0@gmail.com", "password")

    target_project = "python manufacture"

    search_for_project(page, target_project)

    expect(page.get_by_role("heading", name=target_project)).to_be_hidden()


def test_should_be_possible_to_open_free_projects(page: Page):
    page.goto("https://app.testomat.io/projects/")
    login_user(page, "pavitskaya0@gmail.com", "password")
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
    page.goto("https://testomat.io/")


def change_company_id(page: Page):
    page.locator("#company_id").click()
    page.locator("#company_id").select_option("Free Projects")


def login_user(page: Page, email: str, password: str):
    page.locator("#content-desktop #user_email").fill(email)
    page.locator("#content-desktop #user_password").fill(password)
    page.get_by_role("button", name="Sign in").click()
