# ✅ TaskFlow — Gerenciador de Tarefas

## Feito por:

* Isaac William Braz - 44185227

---

## 📋 Tema Escolhido

**Gerenciador de Tarefas**

---

## 🎯 Objetivo do Sistema

O sistema de gerenciamento de tarefas desenvolvido em Python organiza e processa tarefas por meio das três estruturas de dados fundamentais: Lista, Fila e Pilha. Cada estrutura cumpre uma função real dentro da aplicação — não existe apenas para satisfazer requisito.

O projeto aplica os conceitos de estruturas de dados lineares e algoritmos de ordenação implementados manualmente, com um módulo de telemetria que monitora o comportamento do sistema em tempo real, registrando tempo de execução, consumo de memória, latência e escalabilidade de cada operação.

---

## 📦 Funcionalidades Principais

1. **CRUD de Tarefas:** Cadastro, listagem, atualização de status e remoção com rastreamento completo de operações.
2. **Fila de Processamento (FIFO):** Tarefas são enfileiradas e processadas em ordem de chegada, com atualização automática de status.
3. **Histórico e Desfazer (LIFO):** Cada mutação do sistema é empurrada na pilha, permitindo reverter ações.
4. **Ordenação Manual:** Dois algoritmos implementados do zero — Bubble Sort O(n²) e Merge Sort O(n log n) — aplicáveis por qualquer atributo da tarefa.
5. **Benchmark:** Comparação de desempenho entre os dois algoritmos para n=10, n=50 e n=100 elementos.
6. **Painel de Telemetria:** Dashboard em tempo real com tempo de execução, memória, latência e escalabilidade por operação.
7. **Menu Interativo:** Console com cores ANSI que orquestra todas as regras de negócio do sistema.

---

## 🏗️ Estrutura do Sistema

**Estruturas de Dados**
* `Lista` — Repositório central de tarefas. Armazenamento flexível com busca, atualização e remoção por ID.
* `Fila` — Fila FIFO de execução. Representa o fluxo real de processamento de tarefas.
* `Pilha` — Pilha LIFO de histórico. Habilita a funcionalidade de desfazer operações.

**Algoritmos de Ordenação**
* `bubble_sort()` — O(n²) com otimização de early exit para melhor caso O(n).
* `merge_sort()` — O(n log n), divisão recursiva estável, ideal para volumes maiores.

**Núcleo**
* `SistemaGerenciador` — Orquestrador central que conecta as três estruturas e instrumenta cada operação com telemetria.
* `Telemetria` — Módulo transversal de monitoramento usando o padrão wrapper de medição.

**Interface**
* `menu_principal()` e submenus — Camada de apresentação no terminal, consumindo as regras de negócio do `SistemaGerenciador`.

---

## 🔄 Regra de Negócio Complexa

> "Cada operação de mutação (adicionar, remover, atualizar, enfileirar) gera automaticamente um snapshot na Pilha. O mecanismo de desfazer desempilha esse snapshot e reverte o estado exato da Lista ou da Fila para o momento anterior à ação — garantindo rastreabilidade e reversibilidade completas sem persistência externa."

---

## ▶️ Como Executar

**Pré-requisito:** Python 3.10+

O sistema inicializa com 8 tarefas de demonstração prontas para uso.
