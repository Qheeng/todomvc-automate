import re

from playwright.sync_api import Locator, Page, expect

from config import settings
from pages.base_page import BasePage


class TodoPage(BasePage):
    """Page Object for TodoMVC.

    Locators use the standard TodoMVC class names (.todo-list, .toggle, .destroy ...),
    which are shared by every TodoMVC implementation, so the same page object
    also works for other framework examples (Vue, Angular, ...).
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.new_todo_input = page.get_by_placeholder("What needs to be done?")
        self.todo_items = page.locator(".todo-list li")
        self.todo_labels = page.locator(".todo-list li label")
        self.todo_count = page.locator(".todo-count")
        self.toggle_all_label = page.locator("label[for='toggle-all']")
        self.toggle_all_checkbox = page.locator("#toggle-all")
        self.clear_completed_button = page.locator(".clear-completed")
        self.footer = page.locator(".footer")
        self.main_section = page.locator(".main")

    # ---------- navigation ----------
    def open(self) -> "TodoPage":
        self.goto(settings.BASE_URL)
        expect(self.new_todo_input).to_be_visible()
        return self

    # ---------- actions ----------
    def add_todo(self, text: str) -> None:
        self.new_todo_input.fill(text)
        self.new_todo_input.press("Enter")

    def add_todos(self, texts: list[str]) -> None:
        for text in texts:
            self.add_todo(text)

    def item(self, index: int) -> Locator:
        return self.todo_items.nth(index)

    def item_by_text(self, text: str) -> Locator:
        exact_label = self.page.locator("label", has_text=re.compile(rf"^{re.escape(text)}$"))
        return self.todo_items.filter(has=exact_label)

    def complete(self, index: int) -> None:
        self._set_done(index, True)

    def uncomplete(self, index: int) -> None:
        self._set_done(index, False)

    def _set_done(self, index: int, done: bool) -> None:
        # click() instead of check(): with the 'Active'/'Completed' filter the item
        # disappears right after the click, so check() could not verify it and would fail.
        toggle = self.item(index).locator(".toggle")
        if toggle.is_checked() != done:
            toggle.click()

    def toggle_all(self) -> None:
        self.toggle_all_label.click()

    def delete(self, index: int) -> None:
        item = self.item(index)
        item.hover()  # the delete (x) button only shows on hover
        item.locator(".destroy").click()

    def start_editing(self, index: int) -> Locator:
        """Double-click a todo and return its edit input."""
        item = self.item(index)
        item.locator("label").dblclick()
        edit_input = item.locator("input:not(.toggle)")
        expect(edit_input).to_be_visible()
        expect(edit_input).to_be_focused()
        return edit_input

    def edit(self, index: int, new_text: str) -> None:
        edit_input = self.start_editing(index)
        edit_input.fill(new_text)
        edit_input.press("Enter")

    def cancel_edit(self, index: int, new_text: str) -> None:
        edit_input = self.start_editing(index)
        edit_input.fill(new_text)
        edit_input.press("Escape")

    def edit_and_blur(self, index: int, new_text: str) -> None:
        edit_input = self.start_editing(index)
        edit_input.fill(new_text)
        edit_input.blur()

    def filter_by(self, name: str) -> None:
        """name: 'All' | 'Active' | 'Completed'"""
        self.page.get_by_role("link", name=name, exact=True).click()

    def clear_completed(self) -> None:
        self.clear_completed_button.click()

    # ---------- assertions ----------
    def expect_todos(self, texts: list[str]) -> None:
        if texts:
            expect(self.todo_labels).to_have_text(texts)
        else:
            expect(self.todo_items).to_have_count(0)

    def expect_items_left(self, count: int) -> None:
        word = "item" if count == 1 else "items"
        expect(self.todo_count).to_have_text(re.compile(rf"^\s*{count} {word} left"))

    def expect_completed(self, index: int) -> None:
        expect(self.item(index)).to_have_class(re.compile(r"\bcompleted\b"))
        expect(self.item(index).locator(".toggle")).to_be_checked()

    def expect_active(self, index: int) -> None:
        expect(self.item(index)).not_to_have_class(re.compile(r"\bcompleted\b"))
        expect(self.item(index).locator(".toggle")).not_to_be_checked()

    def expect_filter_selected(self, name: str) -> None:
        link = self.page.get_by_role("link", name=name, exact=True)
        expect(link).to_have_class(re.compile(r"\bselected\b"))
