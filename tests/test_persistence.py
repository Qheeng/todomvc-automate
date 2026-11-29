import pytest

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc32_data_persists_after_reload(todo_page):
    """TC-32: Todos and their completed state are kept after reloading the page (localStorage)."""
    todo_page.add_todos(["Buy groceries", "Pay electricity bill"])
    todo_page.complete(1)

    todo_page.reload()

    todo_page.expect_todos(["Buy groceries", "Pay electricity bill"])
    todo_page.expect_active(0)
    todo_page.expect_completed(1)
    todo_page.expect_items_left(1)
