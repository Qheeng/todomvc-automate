import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc18_delete_todo(todo_page):
    """TC-18: Click (x) on a todo -> removed from list and counter."""
    todo_page.add_todos(DEFAULT_TODOS)

    todo_page.delete(1)

    todo_page.expect_todos([DEFAULT_TODOS[0], DEFAULT_TODOS[2]])
    todo_page.expect_items_left(2)


def test_tc19_delete_completed_todo(todo_page):
    """TC-19: Deleting a completed todo does not change the active counter."""
    todo_page.add_todos(DEFAULT_TODOS)
    todo_page.complete(0)

    todo_page.delete(0)

    todo_page.expect_todos(DEFAULT_TODOS[1:])
    todo_page.expect_items_left(2)


def test_tc20_delete_last_todo_hides_footer(todo_page):
    """TC-20: Deleting the only todo -> empty list, footer hidden."""
    todo_page.add_todo("Only one")

    todo_page.delete(0)

    todo_page.expect_todos([])
    expect(todo_page.footer).to_be_hidden()
