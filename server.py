import sqlite3
from pathlib import Path
from contextlib import contextmanager

from mcp.server import MCPServer


# Initialize MCP Server
mcp = MCPServer("Employee Management Server")

# Database location
DB_PATH = Path(__file__).parent / "database" / "employee_db.sqlite3"


# Database connection manager
@contextmanager
def get_db():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# -----------------------------------------
# TOOL 1: LIST EMPLOYEES
# -----------------------------------------

@mcp.tool()
def list_employees(
    search: str = "",
    department_id: int | None = None,
    limit: int = 20
) -> list[dict]:
    """Search employees by name or email, optionally filter by department."""

    limit = max(1, min(limit, 100))

    query = """
        SELECT employee_id, first_name, last_name,
               email, job_title, department_id,
               employment_status, salary_inr
        FROM employees
        WHERE (
            first_name LIKE ?
            OR last_name LIKE ?
            OR email LIKE ?
        )
    """

    params = [f"%{search}%"] * 3

    if department_id is not None:
        query += " AND department_id = ?"
        params.append(department_id)

    query += " ORDER BY employee_id LIMIT ?"
    params.append(limit)

    with get_db() as conn:
        rows = conn.execute(query, params).fetchall()

    return [dict(row) for row in rows]


# -----------------------------------------
# TOOL 2: GET EMPLOYEE
# -----------------------------------------

@mcp.tool()
def get_employee(employee_id: int) -> dict:
    """Retrieve complete employee details using employee ID."""

    with get_db() as conn:

        row = conn.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

    if row is None:
        return {"error": "Employee not found"}

    return dict(row)


# -----------------------------------------
# TOOL 3: ADD EMPLOYEE
# -----------------------------------------

@mcp.tool()
def add_employee(
    first_name: str,
    last_name: str,
    email: str,
    hire_date: str,
    department_id: int,
    job_title: str,
    employment_type: str,
    employment_status: str,
    salary_inr: int
) -> dict:
    """Insert a new employee into the employee database."""

    if salary_inr < 0:
        return {"error": "Salary cannot be negative"}

    try:
        with get_db() as conn:

            cursor = conn.execute(
                """
                INSERT INTO employees (
                    first_name,
                    last_name,
                    email,
                    hire_date,
                    department_id,
                    job_title,
                    employment_type,
                    employment_status,
                    salary_inr
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    first_name,
                    last_name,
                    email,
                    hire_date,
                    department_id,
                    job_title,
                    employment_type,
                    employment_status,
                    salary_inr
                )
            )

            new_id = cursor.lastrowid

        return {
            "message": "Employee added successfully",
            "employee_id": new_id
        }

    except sqlite3.IntegrityError as e:
        return {"error": str(e)}


# -----------------------------------------
# TOOL 4: UPDATE EMPLOYEE
# -----------------------------------------

@mcp.tool()
def update_employee(
    employee_id: int,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
    job_title: str | None = None,
    employment_status: str | None = None,
    salary_inr: int | None = None
) -> dict:
    """Update selected details of an existing employee."""

    updates = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "job_title": job_title,
        "employment_status": employment_status,
        "salary_inr": salary_inr
    }

    updates = {
        key: value
        for key, value in updates.items()
        if value is not None
    }

    if not updates:
        return {"error": "No fields provided for update"}

    if salary_inr is not None and salary_inr < 0:
        return {"error": "Salary cannot be negative"}

    set_clause = ", ".join(
        f"{column} = ?" for column in updates
    )

    values = list(updates.values()) + [employee_id]

    try:
        with get_db() as conn:

            cursor = conn.execute(
                f"""
                UPDATE employees
                SET {set_clause}
                WHERE employee_id = ?
                """,
                values
            )

            if cursor.rowcount == 0:
                return {"error": "Employee not found"}

        return {"message": "Employee updated successfully"}

    except sqlite3.IntegrityError as e:
        return {"error": str(e)}


# -----------------------------------------
# TOOL 5: DELETE EMPLOYEE
# -----------------------------------------

@mcp.tool()
def delete_employee(
    employee_id: int,
    confirm: bool = False
) -> dict:
    """Delete an employee. Explicit confirmation is required."""

    if not confirm:
        return {
            "message": "Deletion not performed. Explicit confirmation required."
        }

    try:
        with get_db() as conn:

            cursor = conn.execute(
                "DELETE FROM employees WHERE employee_id = ?",
                (employee_id,)
            )

            if cursor.rowcount == 0:
                return {"error": "Employee not found"}

        return {"message": "Employee deleted successfully"}

    except sqlite3.IntegrityError:
        return {
            "error": "Cannot delete employee because other employees may reference them as manager."
        }


# -----------------------------------------
# TOOL 6: GET DEPARTMENTS
# -----------------------------------------

@mcp.tool()
def get_departments() -> list[dict]:
    """Retrieve all departments."""

    with get_db() as conn:

        rows = conn.execute(
            "SELECT * FROM departments ORDER BY department_id"
        ).fetchall()

    return [dict(row) for row in rows]


# -----------------------------------------
# TOOL 7: DEPARTMENT STATISTICS
# -----------------------------------------

@mcp.tool()
def get_department_stats() -> list[dict]:
    """Get employee count and average salary for each department."""

    with get_db() as conn:

        rows = conn.execute(
            """
            SELECT
                d.department_name,
                COUNT(e.employee_id) AS employee_count,
                ROUND(AVG(e.salary_inr), 2) AS average_salary
            FROM departments d

            LEFT JOIN employees e
                ON d.department_id = e.department_id

            GROUP BY d.department_id, d.department_name

            ORDER BY employee_count DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]


# -----------------------------------------
# START MCP SERVER
# -----------------------------------------

if __name__ == "__main__":
    mcp.run()