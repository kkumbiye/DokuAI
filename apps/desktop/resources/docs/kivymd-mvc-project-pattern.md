# KivyMD — Script creates a project with the MVC pattern (saved reference)

Source: <https://kivymd.readthedocs.io/en/latest/api/kivymd/tools/patterns/create_project/>

## Overview

> Use a clean architecture for your applications.

KivyMD allows you to quickly create a project template with the MVC pattern. So far, this is the only pattern that this utility offers. You can also include database support in your project. At the moment, support for the Firebase database (the basic implementation of the real time database) and RestDB (the full implementation) is available.

Added in version 1.0.0. See also: [MVC pattern](https://en.wikipedia.org/wiki/Model–view–controller).

## Project creation

Template command:

```
kivymd.create_project \
    name_pattern \
    path_to_project \
    name_project \
    python_version \
    kivy_version
```

Example command:

```
kivymd.create_project \
    MVC \
    /Users/macbookair/Projects \
    MyMVCProject \
    python3.10 \
    2.1.0
```

This command will by default create a project with an MVC pattern. Also, the project will create a virtual environment with Python 3.10, Kivy version 2.1.0 and KivyMD master version.

> Please note that the Python version you specified must be installed on your computer.

## Creating a project using a database

In the following command, you can use one of two database names: `firebase` or `restdb`.

```
kivymd.create_project \
    name_pattern \
    path_to_project \
    name_project \
    python_version \
    kivy_version \
    --name_database restdb
```

## Create project with hot reload

```
kivymd.create_project \
    name_pattern \
    path_to_project \
    name_project \
    python_version \
    kivy_version \
    --use_hotreload yes
```

After creating the project, open the file `main.py`; there is a lot of useful information there. Also, the necessary information is in other modules of the project in the form of comments. So do not forget to look at the source files of the created project.

> **Windows caveat:** On Windows, hot reloading of Python files may not work. (Doku does not use hot reload.)

## Create project with responsive view

When creating a project, you can specify which views should use responsive behavior via `--use_responsive FirstScreen SecondScreen`. See [MDResponsiveLayout](https://kivymd.readthedocs.io/en/latest/components/responsivelayout/) for adaptive views.

## Command-line arguments

**Required:**

- `pattern` — the name of the pattern with which the project will be created (`MVC`)
- `directory` — the directory in which the project will be created
- `name` — project name
- `python_version` — the version of Python (specify as `python3.9` or `python3.8`) with which the virtual environment will be created
- `kivy_version` — the version of Kivy (specify as `2.1.0` or `master`)

**Optional:**

- `name_screen` — the name(s) of the screen class(es) to create (`--name_screen FirstScreen SecondScreen ThirdScreen`)
- `name_database` — provides a template for `firebase` or `restdb.io`
- `use_hotreload` — creates a hot reload entry point to the application
- `use_localization` — creates application localization files
- `use_responsive` — the name/names of the views to use the responsive UI

## How Doku relates

Doku's desktop app mirrors the *spirit* of this template with a structure adapted to its client-server architecture:

- `api.py` plays the "model" role (single source of truth for backend data).
- `screens/<name>/<name>_screen.py` are the controllers (behaviour).
- `screens/<name>/<name>_screen.kv` + `ui/*.kv` are the views (layout).
- `screens/__init__.py` (`VIEWS` / `VIEW_META`) is the routing table the
  app shell uses.

---

*Condensed from the official documentation for offline reference.*
