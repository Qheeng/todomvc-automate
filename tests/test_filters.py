import re

import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression

ACTIVE = [DEFAULT_TODOS[0], DEFAULT_TODOS[2]]
COMPLETED = [DEFAULT_TODOS[1]]


@pytest.fixture
def mixed_todos(todo_page):
    todo_page.add_todos(DEFAULT_TODOS)
    todo_page.complete(1)
    return todo_page


@pytest.mark.smoke
def test_tc21_filter_active(mixed_todos, page):
    """TC-21: Active filter."""
    mixed_todos.filter_by("Active")

    mixed_todos.expect_todos(ACTIVE)
    mixed_todos.expect_filter_selected("Active")
    expect(page).to_have_url(re.compile(r"#/active$"))


@pytest.mark.smoke
def test_tc22_filter_completed(mixed_todos, page):
    """TC-22: Completed filter."""
    mixed_todos.filter_by("Completed")

    mixed_todos.expect_todos(COMPLETED)
    mixed_todos.expect_filter_selected("Completed")
    expect(page).to_have_url(re.compile(r"#/completed$"))


def test_tc23_filter_all(mixed_todos):
    """TC-23: All filter."""
    mixed_todos.filter_by("Completed")
    mixed_todos.filter_by("All")

    mixed_todos.expect_todos(DEFAULT_TODOS)
    mixed_todos.expect_filter_selected("All")


def test_tc24_complete_item_inside_active_filter(mixed_todos):
    """TC-24: Complete a todo inside Active view."""
    mixed_todos.filter_by("Active")

    mixed_todos.complete(0)

    mixed_todos.expect_todos([DEFAULT_TODOS[2]])
    mixed_todos.expect_items_left(1)
