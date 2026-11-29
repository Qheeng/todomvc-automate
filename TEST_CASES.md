# Automation Test Cases – TodoMVC

Target: https://demo.playwright.dev/todomvc/#/
Each test starts with an empty list (new browser context).

| ID | Feature | Scenario | Steps | Expected Result | Priority | Marker | Test function |
|---|---|---|---|---|---|---|---|
| TC-01 | Add | Add one todo | Type "ซื้อนม" → Enter | Todo shown, input cleared, "1 item left" | High | smoke | `test_tc01_add_single_todo` |
| TC-02 | Add | Add several todos | Add 3 todos | Shown in the same order, "3 items left" | High | smoke | `test_tc02_add_multiple_todos_keeps_order` |
| TC-03 | Add | Blank input | Enter with "" / "   " | Nothing added | High | | `test_tc03_blank_todo_is_not_added` |
| TC-04 | Add | Trim spaces | Add "   จ่ายค่าเน็ต   " | Saved as "จ่ายค่าเน็ต" | Medium | | `test_tc04_text_is_trimmed` |
| TC-05 | Add | Special characters | Add Thai, emoji, accents, symbols, numbers | Displayed exactly as typed | Medium | | `test_tc05_special_characters` |
| TC-06 | Add | Long text | Add 255 chars | Saved in full | Low | | `test_tc06_long_text` |
| TC-07 | Add / Security | HTML / script input | Add `<img src=x onerror=alert('xss')>` | Shown as text, no `<img>` rendered, no alert | High | | `test_tc07_html_is_not_executed` |
| TC-08 | Layout | Empty state | Open app, then add 1 todo | Footer hidden when empty, visible after adding | Medium | | `test_tc08_main_and_footer_hidden_when_no_todos` |
| TC-09 | Complete | Complete a todo | Tick first todo | Item has `completed` state, counter −1 | High | smoke | `test_tc09_complete_todo` |
| TC-10 | Complete | Un-complete a todo | Tick then untick | Item active again, counter restored | High | | `test_tc10_uncomplete_todo` |
| TC-11 | Complete | Toggle all | Click toggle-all | All completed, "0 items left" | High | | `test_tc11_toggle_all_completes_all` |
| TC-12 | Complete | Toggle all twice | Click toggle-all 2 times | All active again | Medium | | `test_tc12_toggle_all_twice_reactivates_all` |
| TC-13 | Complete | Toggle-all checkbox state | Complete all one by one, then untick one | Checked only when all completed | Medium | | `test_tc13_toggle_all_state_follows_items` |
| TC-14 | Edit | Enter edit mode | Double-click a todo | Edit box visible and focused | High | | `test_tc14_double_click_opens_edit_mode` |
| TC-15 | Edit | Save edit | Double-click → new text → Enter | New text saved, other todos unchanged | High | smoke | `test_tc15_edit_and_save_with_enter` |
| TC-16 | Edit | Trim on edit | Edit to "   ซื้อผลไม้   " | Saved as "ซื้อผลไม้" | Medium | | `test_tc16_edit_text_is_trimmed` |
| TC-17 | Edit | Edit to empty | Clear text → Enter | Todo removed | Medium | | `test_tc17_edit_to_empty_deletes_todo` |
| TC-18 | Delete | Delete a todo | Hover → click (x) | Removed, counter updated | High | smoke | `test_tc18_delete_todo` |
| TC-19 | Delete | Delete completed todo | Complete then delete | Active counter unchanged | Medium | | `test_tc19_delete_completed_todo` |
| TC-20 | Delete | Delete last todo | Add 1 → delete | Empty list, footer hidden | Medium | | `test_tc20_delete_last_todo_hides_footer` |
| TC-21 | Filter | Active filter | 3 todos (1 completed) → Active | Only 2 active shown, link selected, URL `#/active` | High | smoke | `test_tc21_filter_active` |
| TC-22 | Filter | Completed filter | → Completed | Only completed shown, URL `#/completed` | High | smoke | `test_tc22_filter_completed` |
| TC-23 | Filter | All filter | Completed → All | All todos shown | Medium | | `test_tc23_filter_all` |
| TC-24 | Filter | Complete inside Active view | Active → complete one | Item disappears from view, counter −1 | Medium | | `test_tc24_complete_item_inside_active_filter` |
| TC-25 | Counter | Singular / plural | 1 → 2 → 0 active | "1 item", "2 items", "0 items" | Low | | `test_tc25_counter_singular_and_plural` |
| TC-26 | Clear | Clear completed | 4 todos, 2 completed → Clear completed | Only active remain | High | smoke | `test_tc26_clear_completed_removes_only_completed` |
| TC-27 | Clear | Clear when all completed | Toggle all → Clear completed | List empty, footer hidden | Medium | | `test_tc27_clear_completed_when_all_completed` |
| TC-28 | Edit | Cancel edit with Escape | Double-click → type → Escape | Old text kept | Medium | | `test_tc28_escape_cancels_edit` |
| TC-29 | Edit | Save edit on blur | Double-click → type → click outside | New text saved | Medium | | `test_tc29_blur_saves_edit` |
| TC-30 | Edit | Controls hidden while editing | Double-click a todo | Checkbox and label of that todo hidden | Low | | `test_tc30_other_controls_hidden_while_editing` |
| TC-31 | Clear | Clear button visibility | Add 2 todos → complete 1 | Hidden when nothing completed, visible after | Medium | | `test_tc31_clear_completed_hidden_when_nothing_completed` |
| TC-32 | Persistence | Data kept after reload | Add 2, complete 1 → reload | Same todos and states after reload (localStorage) | High | smoke | `test_tc32_data_persists_after_reload` |
| TC-33 | Negative / Add | Type without Enter | Type text → blur (no Enter) | Nothing added, footer hidden | Medium | negative | `test_tc33_typing_without_enter_does_not_add` |
| TC-34 | Negative / Add | Whitespace-only (tab) | Enter with a tab / spaces + tab | Nothing added | Medium | negative | `test_tc34_whitespace_characters_are_not_added` |
| TC-35 | Negative / Edit | Edit to spaces only | Double-click → "     " → Enter | Todo removed, counter −1 | Medium | negative | `test_tc35_edit_to_spaces_only_deletes_todo` |
| TC-36 | Negative / Edit | Clear text then Escape | Double-click → clear text → Escape | Todo kept with old text (not deleted) | Medium | negative | `test_tc36_escape_after_clearing_text_keeps_todo` |
| TC-37 | Negative / Security | HTML / script in edit | Edit to `<img src=x onerror=alert('xss')>` | Saved as text, no `<img>`, no alert | High | negative | `test_tc37_html_in_edit_is_not_executed` |
| TC-38 | Negative / Edit | Single click | Single-click a todo label | Edit mode NOT opened | Low | negative | `test_tc38_single_click_does_not_open_edit_mode` |
| TC-39 | Negative / Add | Duplicate text | Add "ซื้อนม" twice → complete first | 2 separate todos, second stays active | Low | negative | `test_tc39_duplicate_text_is_not_merged` |
| TC-40 | Negative / Filter | Completed filter, none completed | 3 active → Completed | Empty list, counter "3 items left", Clear hidden | Medium | negative | `test_tc40_completed_filter_with_nothing_completed_is_empty` |
| TC-41 | Negative / Filter | Active filter, all completed | Toggle all → Active | Empty list, "0 items left" | Medium | negative | `test_tc41_active_filter_when_all_completed_is_empty` |
| TC-42 | Negative / Routing | Unknown route | Open `#/does-not-exist` → All | App still works, no todo lost | Low | negative | `test_tc42_unknown_route_does_not_break_app` |

Total: **42 test cases → 48 test runs** (`pytest` shows `48 passed`).

The extra 6 runs come from 3 parametrized test cases – one test case runs once per data set:

| ID | Data sets | Runs | Extra |
|---|---|---|---|
| TC-03 | `""`, `"   "` | 2 | +1 |
| TC-05 | Thai, emoji, accents, symbols, numbers | 5 | +4 |
| TC-34 | tab, spaces + tab | 2 | +1 |
| | | | **+6** |

39 normal test cases × 1 run + 9 runs from the 3 above = 48 runs.

Negative: TC-33 – TC-42 (`pytest -m negative`). TC-03, TC-07, TC-17, TC-28 are negative too.

## Not automated

| Scenario | Reason |
|---|---|
| Visual / responsive layout | Better with screenshot comparison, next step. |
| Browser Back / Forward between filters | Low risk, can add later. |
