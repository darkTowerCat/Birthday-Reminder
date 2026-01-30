import sqlite3
from datetime import datetime
from config import DB_PATH, DATE_FORMAT

def add_person():
    print("\nAdd Person")
    name = input("Name: ").strip()
    if not name:
        print("Name is required.")
        return

    birthday = input(f"Birthday ({DATE_FORMAT}): ").strip()
    try:
        datetime.strptime(birthday, DATE_FORMAT)
    except ValueError:
        print(f"Invalid date format — use {DATE_FORMAT}")
        return

    likes = input("Likes (comma separated): ").strip()
    dislikes = input("Dislikes (comma separated): ").strip()
    relationship = input("Relationship (optional): ").strip()
    notes = input("Notes (optional): ").strip()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO people
        (name, birthday, likes, dislikes, relationship, notes, last_notified)
        VALUES (?, ?, ?, ?, ?, ?, NULL)
    """, (name, birthday, likes, dislikes, relationship, notes))
    conn.commit()
    conn.close()
    print(f"Added: {name}")

def list_people():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM people ORDER BY name")
    rows = cur.fetchall()
    if not rows:
        print("\nNo people in the database.")
    else:
        print("\nPeople in database:")
        for r in rows:
            print(
                f"{r['id']}: {r['name']} — "
                f"{r['birthday']} "
                f"(Likes: {r['likes'] or 'None'}, "
                f"Dislikes: {r['dislikes'] or 'None'})"
            )
    conn.close()

def update_person():
    print("\nUpdate Person")
    list_people()
    pid = input("Enter ID to update (or Enter to cancel): ").strip()
    if not pid:
        print("Update canceled.")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM people WHERE id = ?", (pid,))
    row = cur.fetchone()
    if not row:
        print("No person found with that ID.")
        conn.close()
        return

    print("Leave field blank to keep current value.")

    # Ask for new values, showing current ones
    new_name = input(f"Name [{row['name']}]: ").strip()
    new_bday = input(f"Birthday [{row['birthday']}]: ").strip()
    new_likes = input(f"Likes [{row['likes'] or 'None'}]: ").strip()
    new_dislikes = input(f"Dislikes [{row['dislikes'] or 'None'}]: ").strip()
    new_relation = input(f"Relationship [{row['relationship'] or 'None'}]: ").strip()
    new_notes = input(f"Notes [{row['notes'] or 'None'}]: ").strip()

    # Validate date format if the user entered something
    if new_bday:
        try:
            datetime.strptime(new_bday, DATE_FORMAT)
        except ValueError:
            print(f"Invalid date format; keeping original ({row['birthday']}).")
            new_bday = ""

    # Update only the fields the user provided
    updates = []
    params = []

    if new_name:
        updates.append("name = ?")
        params.append(new_name)
    if new_bday:
        updates.append("birthday = ?")
        params.append(new_bday)
    if new_likes:
        updates.append("likes = ?")
        params.append(new_likes)
    if new_dislikes:
        updates.append("dislikes = ?")
        params.append(new_dislikes)
    if new_relation:
        updates.append("relationship = ?")
        params.append(new_relation)
    if new_notes:
        updates.append("notes = ?")
        params.append(new_notes)

    if updates:
        params.append(pid)
        sql = f"UPDATE people SET {', '.join(updates)} WHERE id = ?"
        cur.execute(sql, params)
        conn.commit()
        print("Update complete.")
    else:
        print("No changes made.")

    conn.close()

def delete_person():
    print("\nDelete Person")
    list_people()
    pid = input("Enter ID to delete (or Enter to cancel): ").strip()
    if not pid:
        print("Delete canceled.")
        return

    confirm = input("Are you sure you want to delete this person? (y/N): ").strip().lower()
    if confirm != "y":
        print("Delete canceled.")
        return

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM people WHERE id = ?", (pid,))
    conn.commit()
    conn.close()
    print("Deleted.")

def search_people():
    term = input("\nSearch term (name, likes, dislikes, relationship): ").strip()
    if not term:
        print("Search canceled.")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    query = """
        SELECT * FROM people
        WHERE name LIKE ? 
           OR likes LIKE ?
           OR dislikes LIKE ?
           OR relationship LIKE ?
        ORDER BY name
    """
    like_term = f"%{term}%"
    cur.execute(query, (like_term, like_term, like_term, like_term))
    rows = cur.fetchall()
    if not rows:
        print("No matches found.")
    else:
        print("\nSearch results:")
        for r in rows:
            print(
                f"{r['id']}: {r['name']} — "
                f"{r['birthday']} "
                f"(Likes: {r['likes'] or 'None'}, "
                f"Dislikes: {r['dislikes'] or 'None'})"
            )
    conn.close()

def main():
    while True:
        print("\nSecond Brain CLI")
        print("1. Add person")
        print("2. List people")
        print("3. Update person")
        print("4. Delete person")
        print("5. Search people")
        print("6. Exit")

        choice = input("Choose an option: ").strip()
        if choice == '1':
            add_person()
        elif choice == '2':
            list_people()
        elif choice == '3':
            update_person()
        elif choice == '4':
            delete_person()
        elif choice == '5':
            search_people()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice — try again.")

if __name__ == "__main__":
    main()

