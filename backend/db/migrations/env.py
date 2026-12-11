from alembic import context

target_metadata = None


def run_migrations_offline():
    context.configure(url="sqlite:///./ai_interviewer.db")
    context.run_migrations()
