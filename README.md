# 🏥 Sistema de Consultas em Python

Este é um sistema simples em **Python** para gerenciamento de **pacientes** e **consultas médicas**.  
O programa roda no terminal e permite cadastrar pacientes, agendar consultas, listar, alterar e excluir informações.

---

## 📌 Funcionalidades

### 👤 Pacientes
- **Cadastrar paciente** (com validação de nome, CPF e telefone)
- **Listar pacientes**
- **Alterar paciente**
- **Excluir paciente** (e todas as suas consultas associadas)

### 📅 Consultas
- **Agendar consulta** (com validação de data/hora e prevenção de conflitos)
- **Listar consultas**
- **Alterar consulta**
- **Cancelar consulta**

---

## ⚙️ Requisitos

- Python **3.8+**
- Não há dependências externas além da biblioteca padrão do Python (`datetime`).

---

## ▶️ Como executar

1. Clone este repositório ou baixe o arquivo `Main.py`.
2. No terminal, vá até a pasta onde o arquivo está localizado.
3. Execute o programa com:

```bash
python Main.py
🖥️ Exemplo de uso
markdown
Copiar código
===== SISTEMA DE CONSULTAS =====
1. Menu Pacientes
2. Menu Consultas
3. Sair
Escolha uma opção: 1

--- MENU PACIENTES ---
1. Cadastrar paciente
2. Listar pacientes
3. Alterar paciente
4. Excluir paciente
5. Voltar ao menu principal
Escolha uma opção: 1

Nome do paciente: João da Silva
CPF do paciente (somente números): 12345678901
Telefone do paciente (8 a 11 dígitos): 11987654321
✅ Paciente 'João da Silva' cadastrado com sucesso.
📌 Estrutura do Projeto
arduino
Copiar código
.
├── Main.py   # Código principal do sistema
└── README.md # Documentação do projeto
