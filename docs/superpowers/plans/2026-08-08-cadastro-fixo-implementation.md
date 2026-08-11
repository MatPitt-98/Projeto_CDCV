# Cadastro Fixo Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Completar o fluxo público de cadastro por digitação com CPF, data de nascimento, telefone e e-mail, validação, revisão e persistência local.

**Architecture:** O fluxo será conduzido por rotas Flask com um campo por etapa. Dados validados ficam na sessão até a confirmação; a persistência ficará isolada em SQLite para não acoplar o formulário à futura configuração por empresa.

**Tech Stack:** Python, Flask 3, SQLite, Jinja2, pytest/unittest.

## Global Constraints

- O MVP valida nome, CPF, data de nascimento, telefone e e-mail antes de salvar.
- O cadastro não será salvo antes da confirmação final.
- Não haverá reconhecimento de voz, teclado virtual, edição, exclusão ou área administrativa neste incremento.
- O modo público somente cria e conclui o próprio cadastro.

### Task 1: Validation and persistence foundations

**Files:**
- Modify: `app/services/validation.py`
- Modify: `app/models.py`
- Modify: `app/__init__.py`
- Test: `tests/test_validation.py`

- [x] Write failing tests for valid/invalid CPF, date, phone, e-mail, and name rules.
- [x] Run the available test command; pytest was unavailable, so direct assertions were used for the same cases.
- [x] Implement normalized validators and a SQLite initialization/insert boundary.
- [x] Run the focused validation assertions and confirm they pass.

### Task 2: Guided public registration flow

**Files:**
- Modify: `app/routes/public.py`
- Modify: `app/templates/public/cadastro_digitando.html`
- Modify: `app/templates/base.html`
- Test: `tests/test_public_routes.py`

- [x] Write route tests for each step, invalid submission, review, confirmation, cancel, and session cleanup.
- [x] Run the focused route tests and fix the SQLite connection lifecycle issue found on Windows.
- [x] Implement POST routes using session keys, redirecting between the five fields and the review page.
- [x] Render accessible labels, error messages, progress text, and review actions.
- [x] Run the focused route tests and confirm they pass.

### Task 3: Integration verification

**Files:**
- Modify: `app/static/css/app.css` only if the completed form needs layout adjustments.
- Test: existing test suite.

- [x] Run the available full unittest suite: 7 tests passed.
- [x] Inspect the changed files and verify no incomplete registration data is persisted after cancel.
- [x] Run compileall and direct validation assertions; both passed.
