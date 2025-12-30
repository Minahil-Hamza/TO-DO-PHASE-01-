# How to Use Todo App in Terminal

## Quick Start

### 1. Open Terminal
- **Windows**: Press `Win + R`, type `cmd`, press Enter
- **Mac**: Press `Cmd + Space`, type "terminal", press Enter
- **Linux**: Press `Ctrl + Alt + T`

### 2. Navigate to Project
```bash
cd C:\Users\hamza\Desktop\TO-DO-LIST
```

### 3. Run the App
```bash
python src/main.py
```

---

## Menu Options

When you see the menu, type a number (1-4) and press Enter:

```
1. Add Task       - Create a new todo
2. View All Tasks - See all your todos in a table
3. Delete Task    - Remove a todo by ID
4. Exit           - Close the app
```

---

## Adding Tasks

**Type:** `1` + Enter

### Example 1: Simple Task (Just Title)
```
Enter task title: Buy groceries
Enter description: [Press Enter to skip]
Enter priority: [Press Enter for default]
Enter tags: [Press Enter to skip]
Enter due date: [Press Enter to skip]
```
✅ Done! Task created with just a title.

### Example 2: Complete Task (All Fields)
```
Enter task title: Team meeting
Enter description: Discuss Q1 goals and review metrics
Enter priority: high
Enter tags: work,meeting,urgent
Enter due date: 2025-12-30 14:00
```
✅ Done! Task created with all details.

### Example 3: Quick Task with Priority
```
Enter task title: Call dentist
Enter description: [Press Enter]
Enter priority: medium
Enter tags: [Press Enter]
Enter due date: [Press Enter]
```
✅ Done!

---

## Viewing Tasks

**Type:** `2` + Enter

### What You'll See
```
┏━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┓
┃ ID ┃ Title            ┃ Priority ┃ Status ┃ Due Date       ┃ Tags        ┃
┡━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━┩
│ 1  │ Buy groceries    │ Medium   │ ✗      │ -              │ -           │
│ 2  │ Team meeting     │ High     │ ✗      │ 2025-12-30 14  │ work, me... │
│ 3  │ Call dentist     │ Medium   │ ✗      │ -              │ -           │
└────┴──────────────────┴──────────┴────────┴────────────────┴─────────────┘

Total: 3 tasks
```

### Columns Explained
- **ID**: Task number (use this for deleting)
- **Title**: Your task description
- **Priority**: High / Medium / Low
- **Status**: ✗ = Pending, ✓ = Completed
- **Due Date**: Deadline or "-" if none
- **Tags**: Categories or "-" if none

---

## Deleting Tasks

**Type:** `3` + Enter

### Step-by-Step
```
Enter task ID to delete: 1

You are about to delete:
  ID: 1
  Title: Buy groceries

Are you sure? (yes/no): yes
```

### Confirmation Options
- Type `yes` or `y` → Task will be deleted ✓
- Type `no` or `n` → Deletion cancelled, task kept

---

## Exiting the App

**Type:** `4` + Enter

You'll see:
```
Thank you for using Todo App!
Goodbye! 👋
```

The app closes and you're back to your terminal.

---

## Tips & Tricks

### Tip 1: Press Enter to Skip Optional Fields
When adding a task, press Enter to skip:
- Description
- Tags
- Due Date

Only the title is required!

### Tip 2: Priority Shortcuts
- Type: `h` or `high` → High priority
- Type: `m` or `medium` → Medium priority (default)
- Type: `l` or `low` → Low priority

### Tip 3: Multiple Tags
Separate tags with commas:
```
Enter tags: work,urgent,meeting
```
Result: Three tags added

### Tip 4: Date Formats
Both formats work:
- `2025-12-30` → Sets time to 00:00
- `2025-12-30 14:00` → Sets specific time

### Tip 5: View Before Delete
Always view your tasks first (option 2) to see the ID numbers before deleting.

---

## Common Workflows

### Daily Morning Routine
```
1. Run app
2. View all tasks (option 2) - see what's pending
3. Add today's tasks (option 1)
4. Exit (option 4)
```

### Task Completion Workflow
```
1. View tasks (option 2)
2. Note completed task IDs
3. Delete completed tasks (option 3)
4. View remaining tasks (option 2)
5. Exit (option 4)
```

### Weekly Planning
```
1. Add multiple tasks for the week
2. Set priorities (high for urgent, medium for normal, low for later)
3. Add due dates for deadlines
4. Tag by category (work, personal, shopping, etc.)
5. View all (option 2) to review your week
```

---

## Error Messages & Solutions

| Error Message | Why It Happened | Solution |
|--------------|-----------------|----------|
| "Title cannot be empty" | Pressed Enter without typing title | Enter a task title |
| "Invalid priority" | Typed something other than high/medium/low | Use: high, medium, or low |
| "Invalid date format" | Wrong date format | Use: YYYY-MM-DD HH:MM |
| "Task ID X not found" | ID doesn't exist or already deleted | View tasks (option 2) to see valid IDs |
| "Invalid option" | Typed number outside 1-4 | Use 1, 2, 3, or 4 only |

---

## Complete Example Session

```
$ python src/main.py

╔════════════════════════════════════════╗
║   TODO APP - BASIC LEVEL (PHASE I)    ║
║   Manage your tasks with ease          ║
╚════════════════════════════════════════╝

=== TODO APP - PHASE I ===
1. Add Task
2. View All Tasks
3. Delete Task
4. Exit

Choose option (1-4): 1

Enter task title: Buy groceries
Enter description (optional, press Enter to skip): Milk, eggs, bread
Enter priority (high/medium/low, default: medium): high
Enter tags (comma-separated, optional): shopping,urgent
Enter due date (YYYY-MM-DD HH:MM, optional): 2025-12-30 18:00

✓ Task created successfully! (ID: 1)

Task Details:
  ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Priority: High
  Status: Pending
  Tags: shopping, urgent
  Due Date: 2025-12-30 18:00
  Created: 2025-12-29 16:00

=== TODO APP - PHASE I ===
1. Add Task
2. View All Tasks
3. Delete Task
4. Exit

Choose option (1-4): 2

┏━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ ID ┃ Title          ┃ Priority ┃ Status ┃ Due Date       ┃ Tags          ┃
┡━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ 1  │ Buy groceries  │ High     │ ✗      │ 2025-12-30 18  │ shopping, ... │
└────┴────────────────┴──────────┴────────┴────────────────┴───────────────┘

Total: 1 task

=== TODO APP - PHASE I ===
1. Add Task
2. View All Tasks
3. Delete Task
4. Exit

Choose option (1-4): 4

Thank you for using Todo App!
Goodbye! 👋

$
```

---

## Keyboard Shortcuts

- **Ctrl + C**: Emergency exit (force quit)
- **Ctrl + Z**: Pause app (Windows)
- **Up Arrow**: Recall previous command (in terminal, not in app)

---

## Installation (One Time Only)

### Optional: Install Rich for Better UI

For colorful tables and better formatting:

```bash
pip install rich
```

This is optional but recommended for a better experience!

---

## Troubleshooting

### "python is not recognized"
**Solution**: Try `python3` instead:
```bash
python3 src/main.py
```

### App doesn't start
**Solution**: Make sure you're in the right directory:
```bash
cd C:\Users\hamza\Desktop\TO-DO-LIST
dir  # Should show 'src' folder
```

### No colored output
**Solution**: Install rich:
```bash
pip install rich
```

### Cannot see table borders
**Solution**:
1. Install rich (above)
2. Or use plain text mode (app works either way)

---

## Need Help?

While using the app:
- Read the prompts carefully
- Press Enter to skip optional fields
- Type `4` to exit anytime
- Restart the app: `python src/main.py`

---

**You're ready to go! Start managing your tasks!** 🎯
