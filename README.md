Polymer Reaction API
============================================================================================================================
A lightweight FastAPI + SQLite service for storing chemical polymer chains and computing their reactions.

A polymer consists of monomers (a–z) and their reactive counterparts (A–Z).
When two adjacent monomers have the same letter but opposite cases (e.g., aA, Bb), they react and disappear.
Reactions continue until the polymer becomes stable.


Features
===========================================================================================================================

- POST /polymers — Store polymers with a timestamp
- GET /polymers — Retrieve stored polymers between two timestamps
- GET /reactor — Combine and fully react polymers in a time range
- GET /health_check — Service health check
- SQLite database with automatic table creation
- Very simple, clean implementation
