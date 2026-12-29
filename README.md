# Sistema de Cadastro de Alunos com Autenticação

[Português](#sistema-de-cadastro-de-alunos-com-autenticação) · [English](#student-registration-system-with-authentication)

Aplicação web desenvolvida com a biblioteca Streamlit, composta por autenticação de usuários e cadastro de alunos. O sistema inclui tela de acesso com e-mail e senha, painel do usuário autenticado, formulário de cadastro, listagem de alunos e edição de registros por meio de janela modal. O estado da sessão é gerenciado pelo recurso `session_state` do Streamlit.

## Execução

```bash
pip install streamlit
streamlit run app.py
```

## Estrutura

- `app.py` — autenticação, painel principal e navegação
- `components/` — componentes de interface: cadastro, listagem e edição
- `controllers/` — carregamento e persistência de dados

---

# Student Registration System with Authentication

[Português](#sistema-de-cadastro-de-alunos-com-autenticação) · [English](#student-registration-system-with-authentication)

Web application developed with the Streamlit library, comprising user authentication and student registration. The system includes a sign-in screen with email and password, an authenticated user dashboard, a registration form, a student listing and record editing through a modal window. Session state is managed through Streamlit's `session_state` feature.

## Running the application

```bash
pip install streamlit
streamlit run app.py
```

## Structure

- `app.py` — authentication, main dashboard and navigation
- `components/` — interface components: registration, listing and editing
- `controllers/` — data loading and persistence
