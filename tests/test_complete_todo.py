import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression


@pytest.fixture
def todos(todo_page):
    todo_page.add_todos(DEFAULT_TODOS)
    return todo_page


@pytest.mark.smoke
def test_tc09_complete_todo(todos):
    """TC-09: Tick a todo -> marked completed, counter decreases."""
    todos.complete(0)

    todos.expect_completed(0)
    todos.expect_active(1)
    todos.expect_items_left(len(DEFAULT_TODOS) - 1)


def test_tc10_uncomplete_todo(todos):
    """TC-10: Untick a completed todo -> active again, counter restored."""
    todos.complete(0)
    todos.uncomplete(0)

    todos.expect_active(0)
    todos.expect_items_left(len(DEFAULT_TODOS))


def test_tc11_toggle_all_completes_all(todos):
    """TC-11: 'Toggle all' marks every todo as completed."""
    todos.toggle_all()

    for i in range(len(DEFAULT_TODOS)):
        todos.expect_completed(i)
    todos.expect_items_left(0)


def test_tc12_toggle_all_twice_reactivates_all(todos):
    """TC-12: Clicking 'Toggle all' again marks every todo as active."""
    todos.toggle_all()
    todos.toggle_all()

    for i in range(len(DEFAULT_TODOS)):
        todos.expect_active(i)
    todos.expect_items_left(len(DEFAULT_TODOS))


def test_tc13_toggle_all_state_follows_items(todos):
    """TC-13: 'Toggle all' checkbox is checked only when all todos are completed."""
    for i in range(len(DEFAULT_TODOS)):
        todos.complete(i)
    expect(todos.toggle_all_checkbox).to_be_checked()

    todos.uncomplete(0)
    expect(todos.toggle_all_checkbox).not_to_be_checked()
