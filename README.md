# Employee Management MCP Server

A custom **Model Context Protocol (MCP) Server** built with Python and SQLite that allows AI assistants to interact with an employee database through natural-language instructions.

The server exposes database operations as MCP tools, enabling AI clients to retrieve, search, insert, update, and delete employee records.

## Project Overview

This project demonstrates how to build a custom MCP server and connect it to an existing relational database.

Instead of directly interacting with SQL queries, an AI assistant can invoke registered MCP tools to perform employee management operations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| MCP Python SDK | MCP server implementation |
| SQLite | Relational database |
| SQLite3 | Database connectivity |
| uv | Python package and dependency management |
| STDIO | MCP communication transport |

## Architecture

```text
       AI Assistant
             |
             |
        MCP Client
             |
             | STDIO
             |
       Python MCP Server
             |
       Registered MCP Tools
             |
       SQLite Database
             |
     Employees & Departments
```

## Features

The server currently provides seven MCP tools.

| Tool | Description |
|---|---|
| `list_employees` | Search employees by name or email and filter by department. |
| `get_employee` | Retrieve complete employee information using employee ID. |
| `add_employee` | Insert a new employee into the database. |
| `update_employee` | Update selected employee details. |
| `delete_employee` | Delete an employee with explicit confirmation. |
| `get_departments` | Retrieve all department information. |
| `get_department_stats` | Retrieve employee counts and average salaries for each department. |

## Database

This implementation currently uses **SQLite** as its relational database.

### Tables

**1. Employees**

Stores employee information, including:
- Employee ID
- First and last name
- Email and phone
- Date of birth
- Hire date
- Department ID
- Job title
- Employment type and status
- Salary
- Manager ID
- Location information

**2. Departments**

Stores:
- Department ID
- Department name
- Division

## Project Structure

```text
employee-mcp-server/
│
├── database/
│   └── employee_db.sqlite3
│
├── tools/
│
├── server.py
├── inspect_db.py
├── main.py
│
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.12 or compatible version
- Git
- uv package manager

### 1. Clone the repository

```bash
git clone https://github.com/sharun0310/MCP-Server.git
```

```bash
cd MCP-Server
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure the database

The server expects the SQLite database at:

```text
database/employee_db.sqlite3
```

Make sure the database is available at this location and contains the required `employees` and `departments` tables.

### 4. Run the MCP server

```bash
uv run server.py
```

The server starts using STDIO transport and waits for an MCP client connection.

## Testing

The MCP server was tested using:

- MCP Inspector
- Visual Studio Code
- GitHub Copilot Chat as an MCP client

All seven tools were registered and tested for database operations.

## Example Natural-Language Queries

An AI assistant connected to this server can handle requests such as:

- Show me the first five employees.
- Find employees working in a particular department.
- Get the complete details of employee ID 1.
- Add a new employee to the database.
- Update an employee's job title.
- Show all available departments.
- Calculate the average salary for each department.

## Project Status

- [x] MCP server initialization
- [x] SQLite database integration
- [x] Employee search and retrieval
- [x] Employee insertion
- [x] Employee update
- [x] Employee deletion with confirmation
- [x] Department retrieval
- [x] Department statistics
- [x] MCP Inspector testing
- [x] GitHub Copilot integration

## Future Improvements

- MySQL/PostgreSQL database integration
- Improved input validation and error handling
- Authentication and authorization
- Additional employee analytics tools
- Improved database security

---

**Project:** Employee Management MCP Server  
**Database:** SQLite  
**Communication:** Model Context Protocol (STDIO)  
**Developer:** Sharun K
