# LawConnect – Database Schema

## 1. Database Information

Database Technology: To be finalized.

Database Status: Not yet implemented.

## 2. Planned Database Entities

The following entities may be required:

- Users
- Documents
- Legal Cases
- Generated Drafts
- Chat History

These entities are proposed and subject to the final database design.

## 3. Table Documentation Template

For every table, document:

### Table Name: [Table Name]

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | To be decided | Primary Key | Unique record identifier |
| created_at | To be decided | To be decided | Record creation timestamp |

## 4. Relationships

Document relationships between database tables.

Example:
- One user may have multiple uploaded documents.
- One user may generate multiple legal drafts.

Confirm relationships during database design.

## 5. Database Configuration

Document database connection settings and environment variable names.

Never store actual database passwords here.

## 6. Database Changes

Record schema modifications, migrations and important decisions.