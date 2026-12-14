# 🏦 App Bancário - Lógica com Python

> Patience, Focus, Aim - The Hunter Knows The Time Of The Hunt

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Concluído-green)
![Nível](https://img.shields.io/badge/Nível-Iniciante-orange)

---

## 📚 O que você vai aprender aqui?

- [ ] Como o `While` repete o menu
- [ ] Como o `If` decide o que mostrar
- [ ] Como o `input` pega a escolha do usuário
- [ ] Como validar senha com segurança básica

---

## ▶️ Como testar agora

<details>
<summary>👉 Clique aqui para ver como rodar</summary>

1. Baixe o arquivo `app_bancario.py`
2. Abra no VS Code ou no celular, no Pydroid
3. Aperte Run
4. Teste isso aqui:

| Digita | O que acontece |
| :--- | :--- |
| 1 | Vai para o saque |
| 2 | Vai para o extrato |
| 0 | Sai da plataforma |
| 3 | Mostra opção inválida |

</details>

---

## 🧠 Desafio interativo - Tenta responder antes de abrir

<details>
<summary>❓ Por que o menu repete sem fechar?</summary>

Porque o `while op != 0` fica rodando enquanto você não digitar 0. Quando você digita 0, ele sai do loop.

</details>

<details>
<summary>❓ O que acontece se errar a senha?</summary>

Ele entra no `else` e mostra `Senha invalida`. Ele não deixa sacar nem ver o extrato.

</details>

<details>
<summary>❓ Por que usamos `\n` e não `/n`?</summary>

O `\n` é o comando que pula linha. O `/n` é só uma barra normal, o Python não entende como quebra de linha.

</details>

---

## 💻 Código principal

```python
while op != 0:
    op = int(input("\n[0] Sair \n[1] Saque \n[2] Extrato \nEscolha: "))
