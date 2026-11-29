import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


def test_tc25_counter_singular_and_plural(todo_page):
    """TC-25: Counter singular / plural."""
    todo_page.add_todo("test 1")
    todo_page.expect_items_left(1)

    todo_page.add_todo("test 2")
    todo_page.expect_items_left(2)

    todo_page.complete(0)
    todo_page.complete(1)
    todo_page.expect_items_left(0)


@pytest.mark.smoke
def test_tc26_clear_completed_removes_only_completed(todo_page):
    """TC-26: Clear completed keeps active todos."""
    todo_page.add_todos(["active 1", "done 1", "active 2", "done 2"])
    todo_page.complete(1)
    todo_page.complete(3)

    todo_page.clear_completed()

    todo_page.expect_todos(["active 1", "active 2"])
    todo_page.expect_items_left(2)


def test_tc27_clear_completed_when_all_completed(todo_page):
    """TC-27: Clear completed when all are completed."""
    todo_page.add_todos(["test 1", "test 2"])
    todo_page.toggle_all()

    todo_page.clear_completed()

    todo_page.expect_todos([])
    expect(todo_page.footer).to_be_hidden()


def test_tc31_clear_completed_hidden_when_nothing_completed(todo_page):
    """TC-31: Clear completed button visibility."""
    todo_page.add_todos(["test 1", "test 2"])
    expect(todo_page.clear_completed_button).to_be_hidden()

    todo_page.complete(0)
    expect(todo_page.clear_completed_button).to_be_visible()
