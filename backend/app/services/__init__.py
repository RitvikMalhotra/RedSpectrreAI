"""Business logic services.

Services contain all application behaviour. They accept a SQLAlchemy ``Session``
and plain arguments, and never import FastAPI - which keeps them callable from
tests, background jobs and future CLI tooling.
"""