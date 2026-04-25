# PostingAgent

## Add users to the database

Run the seed script below to create a local SQLite database and add default users.

```bash
python3 scripts/add_users.py
```

This creates `db/app.db` with a `users` table and inserts (or updates) these users:
- `alice` (`admin`)
- `bob` (`editor`)
- `carol` (`viewer`)
