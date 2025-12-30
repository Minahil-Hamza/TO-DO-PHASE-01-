# Manual Test Checklist for Todo App - Basic Level

Run through this checklist to verify all functionality works correctly.

## Prerequisites
- [ ] Python 3.10+ installed
- [ ] Optional: `pip install rich` for better UI
- [ ] Run: `python src/main.py`

---

## Test Suite 1: Add Task (User Story 1)

### T037: Add task with title only
- [ ] Select option 1 (Add Task)
- [ ] Enter title: "Buy groceries"
- [ ] Press Enter for all optional fields
- [ ] **Expected**: Success message with ID 1, Medium priority

### T038: Add task with title and description
- [ ] Select option 1
- [ ] Title: "Team meeting"
- [ ] Description: "Discuss Q1 goals"
- [ ] Press Enter for other fields
- [ ] **Expected**: Both fields shown in confirmation

### T039: Add task with high priority
- [ ] Select option 1
- [ ] Title: "Review PR"
- [ ] Priority: high
- [ ] **Expected**: Task created with "High" priority

### T040: Add task with due date
- [ ] Select option 1
- [ ] Title: "Dentist appointment"
- [ ] Due date: 2025-12-30 14:00
- [ ] **Expected**: Date saved and displayed

### T041: Add task with tags
- [ ] Select option 1
- [ ] Title: "Project work"
- [ ] Tags: work,urgent
- [ ] **Expected**: Both tags assigned (displayed as "work, urgent")

---

## Test Suite 2: View All Tasks (User Story 2)

### T042: View 3 tasks in table
- [ ] Ensure you have 3+ tasks added
- [ ] Select option 2 (View All Tasks)
- [ ] **Expected**: Table with columns: ID | Title | Priority | Status | Due Date | Tags
- [ ] **Expected**: All 3+ tasks displayed

### T043: View empty task list
- [ ] Delete all tasks OR start fresh app
- [ ] Select option 2
- [ ] **Expected**: "No tasks found. Add your first task to get started!"

### T044: View tasks with different priorities
- [ ] Add tasks with High, Medium, Low priorities
- [ ] Select option 2
- [ ] **Expected**: Priorities display as "High", "Medium", "Low" (title case)

### T045: View pending status symbol
- [ ] Select option 2 (view any tasks)
- [ ] **Expected**: All tasks show ✗ symbol in Status column

### T046: View tasks with tags
- [ ] Add task with tags
- [ ] Select option 2
- [ ] **Expected**: Tags displayed in readable format (comma-separated)

---

## Test Suite 3: Delete Task (User Story 3)

### T047: Delete task - confirmation prompt
- [ ] Add a task and note its ID
- [ ] Select option 3 (Delete Task)
- [ ] Enter the task ID
- [ ] **Expected**: Confirmation prompt shows task details and asks "Are you sure? (yes/no):"

### T048: Confirm deletion with "yes"
- [ ] Delete task
- [ ] Type: yes
- [ ] **Expected**: Success message "Task ID X deleted successfully."
- [ ] Select option 2 to verify task is gone

### T049: Cancel deletion with "no"
- [ ] Delete task
- [ ] Type: no
- [ ] **Expected**: "Deletion cancelled."
- [ ] Select option 2 to verify task still exists

### T050: Delete non-existent task ID
- [ ] Select option 3
- [ ] Enter ID: 999
- [ ] **Expected**: Error "✗ Error: Task ID 999 not found"

### T051: Delete from list of 3 tasks
- [ ] Ensure you have 3 tasks (IDs 1, 2, 3)
- [ ] Delete task ID 2
- [ ] Confirm with "yes"
- [ ] Select option 2
- [ ] **Expected**: Only tasks 1 and 3 remain

---

## Test Suite 4: Edge Cases & Validation

### T052: Empty title validation
- [ ] Select option 1
- [ ] Title: [Press Enter without typing]
- [ ] **Expected**: Error "✗ Error: Title cannot be empty. Please enter a title."

### T053: Invalid priority validation
- [ ] Select option 1
- [ ] Title: "Test task"
- [ ] Priority: urgent
- [ ] **Expected**: Error "✗ Error: Invalid priority. Please choose: high, medium, or low."

### T054: Invalid date format validation
- [ ] Select option 1
- [ ] Title: "Test task"
- [ ] Due date: 12/30/2025
- [ ] **Expected**: Error "✗ Error: Invalid date format. Please use: YYYY-MM-DD HH:MM"

### T055: Title too long validation
- [ ] Select option 1
- [ ] Title: [Type 201+ characters - copy/paste recommended]
- [ ] **Expected**: Error "✗ Error: Title too long. Maximum 200 characters allowed."

### T056: Description too long validation
- [ ] Select option 1
- [ ] Title: "Test"
- [ ] Description: [Type 1001+ characters]
- [ ] **Expected**: Error "✗ Error: Description too long. Maximum 1000 characters allowed."

### T057: Invalid menu option validation
- [ ] At main menu, type: 5
- [ ] **Expected**: Error "✗ Error: Invalid option. Please choose 1-4."

### T058: Test exit functionality
- [ ] Select option 4 (Exit)
- [ ] **Expected**: Goodbye message displayed
- [ ] **Expected**: Application exits cleanly

---

## Summary

**Total Tests**: 22
- [ ] **User Story 1 (Add)**: 5 tests
- [ ] **User Story 2 (View)**: 5 tests
- [ ] **User Story 3 (Delete)**: 5 tests
- [ ] **Edge Cases**: 7 tests

**Pass/Fail**: ___/22

**Notes**:
[Write any issues or observations here]

---

## Quick Reference

**Run Application**:
```bash
python src/main.py
```

**Install Optional Dependency**:
```bash
pip install rich
```

**Expected Behavior**:
- ✓ in green = success
- ✗ in red = error
- Tables formatted with borders (if rich installed)
- Clear error messages for all validation failures
