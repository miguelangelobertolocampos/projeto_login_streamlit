# Sistema de Cadastro com Login (Streamlit)

> 🇧🇷 Português · 🇺🇸 [English below](#registration-system-with-login-streamlit)

Aplicação web em [Streamlit](https://streamlit.io) com **autenticação de usuários** e **cadastro de alunos**: login com email e senha, dashboard do usuário logado, formulário de cadastro, listagem de alunos e edição via modal. O estado da sessão é gerenciado com `st.session_state`.

## ▶️ Como executar

```bash
pip install streamlit
streamlit run app.py
```

## 🗂️ Estrutura

- `app.py` — login, logout, dashboard e navegação em abas
- `components/` — componentes de interface (cadastro, listagem e modal de edição)
- `controllers/` — carregamento e persistência de usuários/alunos

---

# Registration System with Login (Streamlit)

> 🇺🇸 English · 🇧🇷 [Português acima](#sistema-de-cadastro-com-login-streamlit)

[Streamlit](https://streamlit.io) web application with **user authentication** and **student registration**: email/password login, logged-in user dashboard, registration form, student listing and edit modal. Session state is managed with `st.session_state`.

## ▶️ How to run

```bash
pip install streamlit
streamlit run app.py
```

## 🗂️ Structure

- `app.py` — login, logout, dashboard and tab navigation
- `components/` — UI components (registration, listing and edit modal)
- `controllers/` — user/student loading and persistence
