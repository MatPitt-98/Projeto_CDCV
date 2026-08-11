# Cadastro por Voz Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Permitir que o cliente dite os cinco campos do cadastro, confirme cada transcrição e envie os valores ao fluxo de revisão existente.

**Architecture:** A captura será feita no navegador com Web Speech API em `pt-BR`. O servidor receberá apenas os textos confirmados, validará todos os campos com as regras existentes e colocará os dados na sessão antes de redirecionar à revisão.

**Tech Stack:** Flask, Jinja2, JavaScript Web Speech API, SQLite existente.

## Global Constraints

- Nenhum cadastro será salvo sem revisão e confirmação final.
- A transcrição será exibida antes de ser aceita.
- A digitação continuará disponível quando o navegador não suportar voz ou após três falhas.
- O áudio não será enviado ao servidor nesta primeira etapa.

### Task 1: Voice submission endpoint

- [x] Add route tests for valid confirmed values and invalid server-side validation.
- [x] Implement the POST endpoint using the existing validation functions and session fields.

### Task 2: Voice interface

- [x] Render one voice step at a time with transcript, confirmation, correction, retry and typing fallback controls.
- [x] Implement browser recognition in `app.js` with `pt-BR` and no-op fallback when unsupported.
- [x] Add static asset and route assertions.

### Task 3: Verification

- [x] Run the full unittest suite.
- [x] Validate JavaScript syntax and ensure existing typing/admin flows remain green.
