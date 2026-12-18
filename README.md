# Employee Directory Manager

A simple CRUD (Create, Read, Update, Delete) application built with Python. It stores employee records using a dictionary, a tuple and a list, and saves the data in a JSON file.

## Features

- Add a new employee
- View one employee or all employees
- Update employee details
- Delete an employee
- Data is saved automatically in `employees.json` and loaded again on startup
- Two interfaces: a Tkinter GUI and a terminal menu

## Data Structures Used

| Structure | Where it is used | Why |
|---|---|---|
| **Dictionary** | `employees = {}` with Employee ID as the key | Fast lookup of a record by its unique ID |
| **Tuple** | `(birthdate, joining_date)` | Immutable data. To update it, a new tuple is created |
| **List** | `skills` | One employee can have many skills, and the list can change |

Each record has this structure:

```python
employees = {
    "101": ["Rahul", ("12-04-1995", "01-08-2022"), ["Python", "SQL"]]
}
```

## Project Structure

```
EmployeeDirectory/
├── backend.py        # Logic: CRUD functions and JSON save/load
├── employee_gui.py   # Frontend: Tkinter window
├── app.py            # Frontend: terminal menu
└── employees.json    # Saved data (created automatically)
```

`backend.py` contains all the logic. Both `employee_gui.py` and `app.py` only handle the user interface and call functions from `backend.py`.

## Requirements

- Python 3.8 or higher
- No extra libraries needed. `tkinter` and `json` come with Python.

## How to Run

1. Keep all `.py` files in the same folder.
2. Run the GUI version:

   ```
   python employee_gui.py
   ```

3. Or run the terminal version:

   ```
   python app.py
   ```

Do not run `backend.py` directly.

## How to Use the GUI

| Action | Steps |
|---|---|
| **Add** | Fill in all fields and click **Add** |
| **Read** | Click a row in the table to load it into the form |
| **Update** | Click a row, edit the fields, then click **Update** |
| **Delete** | Click a row, click **Delete**, then confirm |
| **Clear** | Click **Clear** to empty the form |

## Date Format

Use `DD-MM-YYYY`, for example `12-04-1995`.

## Notes

- The Employee ID must be unique.
- JSON has no tuple type, so tuples are saved as lists and converted back to tuples when loaded.
- Data is stored in `employees.json` in the same folder as `backend.py`.

## Author

Your Name
