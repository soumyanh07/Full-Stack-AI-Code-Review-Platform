"""Create base repository and source-file tables."""

from alembic import op
import sqlalchemy as sa


revision = "0000_repository_base"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "repositories",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("url", sa.String(500), nullable=False),
        sa.Column("local_path", sa.String(500), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("url", name="repositories_url_key"),
    )

    op.create_index(
        "ix_repositories_id",
        "repositories",
        ["id"],
        unique=False,
    )

    op.create_table(
        "source_files",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("repository_id", sa.Integer(), nullable=True),
        sa.Column("path", sa.String(1000), nullable=True),
        sa.Column("language", sa.String(50), nullable=True),
        sa.Column("content", sa.Text(), nullable=True),
        sa.Column("source_metadata", sa.JSON(), nullable=True),
        sa.ForeignKeyConstraint(
            ["repository_id"],
            ["repositories.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_source_files_id",
        "source_files",
        ["id"],
        unique=False,
    )


def downgrade():
    op.drop_index("ix_source_files_id", table_name="source_files")
    op.drop_table("source_files")

    op.drop_index("ix_repositories_id", table_name="repositories")
    op.drop_table("repositories")
