# AirBnB Clone - The Console

## Description

This project is the first phase of building a full-stack **AirBnB clone** web application. It implements a command-line interpreter (`hbnb`) to manage AirBnB objects (`BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, and `Review`) along with a JSON file storage engine (`FileStorage`) for object serialization and deserialization, backed by a comprehensive unit test suite.

### Storage Flow

```text
<Instance> -> to_dict() -> <dict> -> JSON dump -> <JSON string> -> file.json -> JSON load -> <dict> -> <Instance>
```

### Project Structure

```text
alche-AirBnB_clone/
├── AUTHORS
├── README.md
├── console.py
├── models/
│   ├── __init__.py
│   ├── amenity.py
│   ├── base_model.py
│   ├── city.py
│   ├── place.py
│   ├── review.py
│   ├── state.py
│   ├── user.py
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py
└── tests/
    └── test_models/
        ├── __init__.py
        ├── test_amenity.py
        ├── test_base_model.py
        ├── test_city.py
        ├── test_place.py
        ├── test_review.py
        ├── test_state.py
        ├── test_user.py
        └── test_engine/
            ├── __init__.py
            └── test_file_storage.py
```

---

## Command Interpreter (`hbnb`)

### How to Start It

1. Clone the repository and navigate into the project directory:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/alche-AirBnB_clone.git
   cd alche-AirBnB_clone
   ```

2. Run `console.py` in **interactive mode**:
   ```bash
   ./console.py
   ```

3. Or run `console.py` in **non-interactive mode**:
   ```bash
   echo "help" | ./console.py
   ```

### How to Use It

| Command | Syntax | Description |
| :--- | :--- | :--- |
| `help` | `help` or `help <command>` | Lists all documented commands or displays help for `<command>`. |
| `create` | `create <ClassName>` | Creates a new instance of `<ClassName>`, saves it to `file.json`, and prints its `id`. |
| `show` | `show <ClassName> <id>` | Prints the string representation of an instance based on `<ClassName>` and `<id>`. |
| `all` | `all` or `all <ClassName>` | Prints string representations of all instances, or all instances of `<ClassName>`. |
| `update` | `update <ClassName> <id> <attribute> "<value>"` | Updates or adds an attribute on an instance and saves changes to `file.json`. |
| `destroy` | `destroy <ClassName> <id>` | Deletes an instance based on `<ClassName>` and `<id>` and saves changes to `file.json`. |
| `quit` | `quit` | Exits the command interpreter. |
| `EOF` | `Ctrl+D` (`EOF`) | Exits the command interpreter. |

### Examples

#### Interactive Mode

```text
$ ./console.py
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  all  create  destroy  help  quit  show  update

(hbnb) help quit
Quit command to exit the program

(hbnb) create BaseModel
49faff9a-6318-451f-87b6-910505c55907
(hbnb) show BaseModel 49faff9a-6318-451f-87b6-910505c55907
[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2026, 10, 26, 12, 0, 0, 123456), 'updated_at': datetime.datetime(2026, 10, 26, 12, 0, 0, 123456)}
(hbnb) update BaseModel 49faff9a-6318-451f-87b6-910505c55907 first_name "Betty"
(hbnb) show BaseModel 49faff9a-6318-451f-87b6-910505c55907
[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2026, 10, 26, 12, 0, 0, 123456), 'updated_at': datetime.datetime(2026, 10, 26, 12, 5, 0, 654321), 'first_name': 'Betty'}
(hbnb) all BaseModel
["[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2026, 10, 26, 12, 0, 0, 123456), 'updated_at': datetime.datetime(2026, 10, 26, 12, 5, 0, 654321), 'first_name': 'Betty'}"]
(hbnb) destroy BaseModel 49faff9a-6318-451f-87b6-910505c55907
(hbnb) show BaseModel 49faff9a-6318-451f-87b6-910505c55907
** no instance found **
(hbnb) quit
$
```

#### Non-Interactive Mode

```text
$ echo "help" | ./console.py
(hbnb)

Documented commands (type help <topic>):
========================================
EOF  all  create  destroy  help  quit  show  update
(hbnb)
$
```

---

## Running Unit Tests

Execute the entire test suite:

```bash
python3 -m unittest discover tests
```

Run tests in non-interactive mode:

```bash
echo "python3 -m unittest discover tests" | bash
```

---

## Authors

* **Nelson Fodjo Kamdoum** - [GitHub](https://github.com/NelsonFodjo)
* **Lovella Nkusi** - [GitHub](https://github.com/Lovella-ntl)