import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression

ACTIVE = ["Buy groceries", "Read a book"]
COMPLETED = ["Pay electricity bill"]


@pytest.fixture
def mixed_todos(todo_page):
    todo_page.add_todos(["Buy groceries", "Pay electricity bill", "Read a book"])
    todo_page.complete(1)
    return todo_page


@pytest.mark.smoke
def test_tc21_filter_active(mixed_todos, page):
    """TC-21: 'Active' filter shows only active todos."""
    mixed_todos.filter_by("Active")

    mixed_todos.expect_todos(ACTIVE)
    mixed_todos.expect_filter_selected("Active")
    expect(page).to_have_url(re.compile(r"#/active$"))


@pytest.mark.smoke
def test_tc22_filter_completed(mixed_todos, page):
    """TC-22: 'Completed' filter shows only completed todos."""
    mixed_todos.filter_by("Completed")

    mixed_todos.expect_todos(COMPLETED)
    mixed_todos.expect_filter_selected("Completed")
    expect(page).to_have_url(re.compile(r"#/completed$"))


def test_tc23_filter_all(mixed_todos):
    """TC-23: Back to 'All' shows every todo again."""
    mixed_todos.filter_by("Completed")
    mixed_todos.filter_by("All")

    mixed_todos.expect_todos(["Buy groceries", "Pay electricity bill", "Read a book"])
    mixed_todos.expect_filter_selected("All")


def test_tc24_complete_item_inside_active_filter(mixed_todos):
    """TC-24: Completing a todo while on 'Active' removes it from the view."""
    mixed_todos.filter_by("Active")

    mixed_todos.complete(0)

    mixed_todos.expect_todos(["Read a book"])
    mixed_todos.expect_items_left(1)
