table_task = """
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        photo TEXT,
        task_id INTEGER NOT NULL
    
    )
"""

insert_task = "INSERT INTO tasks(name, photo, task_id) VALUES (?,?,?)"


table_task_detail = """
    CREATE TABLE IF NOT EXISTS tasks_detail(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT,
        deadline TEXT,
        duration TEXT,
        task_id INTEGER NOT NULL
    
    )
"""

insert_task_detail = "INSERT INTO tasks_detail(description, deadline, duration, task_id) VALUES (?,?,?,?)"


get_task = """
    SELECT name, pr.photo, description, deadline, duration, pr.task_id 
    FROM tasks pr
    INNER JOIN tasks_detail prd on pr.task_id = prd.task_id;
"""


update_task = 'UPDATE {table} SET {field} = ? WHERE task_id = ?'


delete_task = 'DELETE FROM {table} WHERE task_id = ?'