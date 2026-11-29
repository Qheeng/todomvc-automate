import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS, XSS_PAYLOAD

pytestmark = [pytest.mark.regression, pytest.mark.negative]


@pytest.fixture
def todos(todo_page):
    todo_page.add_todos(DEFAULT_TODOS)
    return todo_page


def test_tc33_typing_without_enter_does_not_add(todo_page):
    """TC-33: Type without Enter."""
    todo_page.new_todo_input.fill("ยังไม่กด enter")
    todo_page.new_todo_input.blur()

    todo_page.expect_todos([])
    expect(todo_page.footer).to_be_hidden()


@pytest.mark.parametrize("blank", ["\t", "  \t  "], ids=["tab", "spaces_and_tab"])
def test_tc34_whitespace_characters_are_not_added(todo_page, blank):
    """TC-34: Tab / whitespace only."""
    todo_page.add_todo(blank)

    todo_page.expect_todos([])


def test_tc35_edit_to_spaces_only_deletes_todo(todos):
    """TC-35: Edit to spaces only."""
    todos.edit(1, "     ")

    todos.expect_todos([DEFAULT_TODOS[0], DEFAULT_TODOS[2]])
    todos.expect_items_left(2)


def test_tc36_escape_after_clearing_text_keeps_todo(todos):
    """TC-36: Clear text then Escape."""
    todos.cancel_edit(1, "")

    todos.expect_todos(DEFAULT_TODOS)


def test_tc37_html_in_edit_is_not_executed(todos, page):
    """TC-37: HTML/script in edit is not executed."""
    dialogs = []
    page.on("dialog", lambda dialog: (dialogs.append(dialog.message), dialog.dismiss()))

    todos.edit(0, XSS_PAYLOAD)

    todos.expect_todos([XSS_PAYLOAD, *DEFAULT_TODOS[1:]])
    expect(page.locator(".todo-list img")).to_have_count(0)
    assert dialogs == [], f"Script was executed, dialog shown: {dialogs}"


def test_tc38_single_click_does_not_open_edit_mode(todos):
    """TC-38: Single click does not open edit mode."""
    todos.item(0).locator("label").click()

    expect(todos.item(0).locator("input:not(.toggle)")).to_be_hidden()
    expect(todos.item(0).locator("label")).to_be_visible()


def test_tc39_duplicate_text_is_not_merged(todo_page):
    """TC-39: Duplicate text."""
    todo_page.add_todos(["ซื้อนม", "ซื้อนม"])

    todo_page.expect_todos(["ซื้อนม", "ซื้อนม"])
    todo_page.complete(0)
    todo_page.expect_active(1)
    todo_page.expect_items_left(1)


def test_tc40_completed_filter_with_nothing_completed_is_empty(todos):
    """TC-40: Completed filter, nothing completed."""
    todos.filter_by("Completed")

    todos.expect_todos([])
    todos.expect_items_left(len(DEFAULT_TODOS))
    expect(todos.clear_completed_button).to_be_hidden()


def test_tc41_active_filter_when_all_completed_is_empty(todos):
    """TC-41: Active filter, all completed."""
    todos.toggle_all()
    todos.filter_by("Active")

    todos.expect_todos([])
    todos.expect_items_left(0)


def test_tc42_unknown_route_does_not_break_app(todos, page):
    """TC-42: Unknown route."""
    page.goto(page.url.split("#")[0] + "#/does-not-exist")

    expect(todos.new_todo_input).to_be_visible()
    todos.filter_by("All")
    todos.expect_todos(DEFAULT_TODOS)
