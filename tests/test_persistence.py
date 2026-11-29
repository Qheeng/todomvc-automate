import pytest

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc32_data_persists_after_reload(todo_page):
    """TC-32: Data kept after reload."""
    todo_page.add_todos(DEFAULT_TODOS[:2])
    todo_page.complete(1)

    todo_page.reload()

    todo_page.expect_todos(DEFAULT_TODOS[:2])
    todo_page.expect_active(0)
    todo_page.expect_completed(1)
    todo_page.expect_items_left(1)
