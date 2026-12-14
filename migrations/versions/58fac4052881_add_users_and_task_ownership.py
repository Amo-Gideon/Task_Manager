"""add users and task ownership

Revision ID: 58fac4052881
Revises: 76fb3919b95f
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "58fac4052881"
down_revision: Union[str, Sequence[str], None] = "76fb3919b95f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Create users table.
    op.create_table(
        "users",
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.PrimaryKeyConstraint("user_id"),
    )

    op.create_index(
        "ix_users_email", "users", ["email"], unique=True
    )
    op.create_index(
        "ix_users_user_id", "users", ["user_id"], unique=False
    )

    # 2. Add user_id temporarily as nullable.
    op.add_column(
        "tasks",
        sa.Column("user_id", sa.Integer(), nullable=True),
    )

    # 3. Create a reserved legacy account.
    connection = op.get_bind()

    result = connection.execute(
        sa.text("""
            INSERT INTO users (email, password_hash)
            VALUES (:email, :password_hash)
            RETURNING user_id
        """),
        {
            "email": "legacy-tasks@local.invalid",
            "password_hash": "!LEGACY_ACCOUNT_NO_LOGIN!",
        },
    )

    legacy_user_id = result.scalar_one()

    # 4. Assign all existing tasks to the legacy account.
    connection.execute(
        sa.text("""
            UPDATE tasks
            SET user_id = :user_id
            WHERE user_id IS NULL
        """),
        {"user_id": legacy_user_id},
    )

    # 5. Enforce ownership for all tasks.
    op.alter_column(
        "tasks",
        "user_id",
        existing_type=sa.Integer(),
        nullable=False,
    )

    # 6. Add index and named foreign key.
    op.create_index(
        "ix_tasks_user_id", "tasks", ["user_id"], unique=False
    )

    op.create_foreign_key(
        "fk_tasks_user_id_users",
        "tasks",
        "users",
        ["user_id"],
        ["user_id"],
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_tasks_user_id_users",
        "tasks",
        type_="foreignkey",
    )

    op.drop_index("ix_tasks_user_id", table_name="tasks")

    op.drop_column("tasks", "user_id")

    op.drop_index("ix_users_user_id", table_name="users")
    op.drop_index("ix_users_email", table_name="users")

    op.drop_table("users")
