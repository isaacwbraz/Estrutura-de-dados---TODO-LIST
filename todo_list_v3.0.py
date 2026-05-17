"""
╔══════════════════════════════════════════════════════════════════╗
║           GERENCIADOR DE TAREFAS - SISTEMA COMPLETO             ║
║                                                                  ║
║  Estruturas de Dados: Lista, Fila, Pilha                        ║
║  Algoritmos de Ordenação: Bubble Sort, Merge Sort               ║
║  Telemetria: Tempo de Execução, Memória, Latência, Escalab.     ║
╚══════════════════════════════════════════════════════════════════╝
"""

import time
import sys
import os
import datetime
import random

#  TELEMETRIA

class Telemetria:
    """Monitora e registra métricas do sistema em tempo real."""

    def __init__(self):
        self.registros = []          # histórico completo
        self.tempo_inicio = time.time()

    def medir(self, operacao: str, func, *args, **kwargs):
        """
        Executa 'func(*args, **kwargs)', mede tempo e memória,
        registra e retorna o resultado.
        """
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fim = time.perf_counter()

        duracao_ms = (fim - inicio) * 1000
        memoria_kb = sys.getsizeof(resultado) if resultado is not None else 0

        registro = {
            "operacao": operacao,
            "timestamp": datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3],
            "duracao_ms": round(duracao_ms, 4),
            "memoria_kb": round(memoria_kb / 1024, 4),
            "uptime_s": round(time.time() - self.tempo_inicio, 2),
        }
        self.registros.append(registro)
        return resultado

    def exibir_painel(self):
        """Exibe o painel de telemetria completo no terminal."""
        limpar_tela()
        largura = 70

        print("╔" + "═" * (largura - 2) + "╗")
        print("║" + " FASE 3: TELEMETRIA E MONITORAMENTO ".center(largura - 2) + "║")
        print("╠" + "═" * (largura - 2) + "╣")

        if not self.registros:
            print("║" + "  Nenhuma operação registrada ainda.".ljust(largura - 2) + "║")
            print("╚" + "═" * (largura - 2) + "╝")
            return

        # Tempo de Execução
        print("║" + " 📊 TEMPO DE EXECUÇÃO (ms) por operação:".ljust(largura - 2) + "║")
        print("╠" + "─" * (largura - 2) + "╣")
        for r in self.registros[-10:]:   # últimas 10
            barra = _barra(r["duracao_ms"], max_val=200, largura=20)
            linha = f"  {r['timestamp']}  {r['operacao']:<22} {barra} {r['duracao_ms']:.2f}ms"
            print("║" + linha.ljust(largura - 2) + "║")

        print("╠" + "═" * (largura - 2) + "╣")

        # Consumo de Memória 
        total_mem = sum(r["memoria_kb"] for r in self.registros)
        print("║" + f"  💾 CONSUMO DE MEMÓRIA TOTAL: {total_mem:.4f} KB".ljust(largura - 2) + "║")

        # Latência
        print("╠" + "─" * (largura - 2) + "╣")
        print("║" + " ⏱  LATÊNCIA (ms) — últimas operações:".ljust(largura - 2) + "║")
        ultimas = self.registros[-5:]
        for r in ultimas:
            linha = f"  {r['operacao']:<30} {r['duracao_ms']:.4f} ms"
            print("║" + linha.ljust(largura - 2) + "║")

        #Escalabilidade 
        print("╠" + "═" * (largura - 2) + "╣")
        print("║" + " 📈 ESCALABILIDADE (operações × tempo médio):".ljust(largura - 2) + "║")
        agrupado = {}
        for r in self.registros:
            op = r["operacao"]
            agrupado.setdefault(op, []).append(r["duracao_ms"])
        for op, tempos in agrupado.items():
            media = sum(tempos) / len(tempos)
            n = len(tempos)
            linha = f"  {op:<28}  n={n:<4}  média={media:.4f}ms"
            print("║" + linha.ljust(largura - 2) + "║")

        # Uptime 
        print("╠" + "─" * (largura - 2) + "╣")
        uptime = round(time.time() - self.tempo_inicio, 2)
        print("║" + f"  🕐 Uptime do sistema: {uptime}s   |   Total de operações: {len(self.registros)}".ljust(largura - 2) + "║")
        print("╚" + "═" * (largura - 2) + "╝")

    def resumo_rapido(self) -> str:
        if not self.registros:
            return "(sem dados)"
        ultima = self.registros[-1]
        return f"{ultima['operacao']} → {ultima['duracao_ms']:.4f}ms"


def _barra(valor, max_val=200, largura=20) -> str:
    """Gera uma barra ASCII proporcional."""
    prop = min(valor / max_val, 1.0)
    preenchido = int(prop * largura)
    return "[" + "█" * preenchido + "░" * (largura - preenchido) + "]"


#  ESTRUTURAS DE DADOS

class Lista:
    """
    Lista dinâmica para armazenar tarefas.
    Comportamento: armazenamento flexível com acesso por índice.
    """

    def __init__(self):
        self._dados = []

    # ── Operações básicas
    def adicionar(self, item):
        self._dados.append(item)

    def remover_por_id(self, task_id: int) -> bool:
        for i, t in enumerate(self._dados):
            if t["id"] == task_id:
                self._dados.pop(i)
                return True
        return False

    def buscar_por_id(self, task_id: int):
        for t in self._dados:
            if t["id"] == task_id:
                return t
        return None

    def atualizar(self, task_id: int, campo: str, valor) -> bool:
        t = self.buscar_por_id(task_id)
        if t:
            t[campo] = valor
            return True
        return False

    def tamanho(self) -> int:
        return len(self._dados)

    def esta_vazia(self) -> bool:
        return len(self._dados) == 0

    def todos(self) -> list:
        return list(self._dados)

    def copiar(self) -> list:
        return [dict(t) for t in self._dados]


class Fila:
    """
    Fila FIFO para processamento de tarefas.
    Comportamento: First-In, First-Out — representa o fluxo de execução.
    """

    def __init__(self):
        self._dados = []

    def enfileirar(self, item):
        """Adiciona ao final da fila."""
        self._dados.append(item)

    def desenfileirar(self):
        """Remove e retorna o primeiro elemento."""
        if self.esta_vazia():
            raise IndexError("Fila vazia — não é possível desenfileirar.")
        return self._dados.pop(0)

    def frente(self):
        """Retorna o primeiro sem remover."""
        if self.esta_vazia():
            return None
        return self._dados[0]

    def tamanho(self) -> int:
        return len(self._dados)

    def esta_vazia(self) -> bool:
        return len(self._dados) == 0

    def todos(self) -> list:
        return list(self._dados)


class Pilha:
    """
    Pilha LIFO para histórico e desfazer operações.
    Comportamento: Last-In, First-Out — histórico de ações.
    """

    def __init__(self):
        self._dados = []

    def empurrar(self, item):
        """Adiciona no topo da pilha."""
        self._dados.append(item)

    def desempilhar(self):
        """Remove e retorna o topo."""
        if self.esta_vazia():
            raise IndexError("Pilha vazia — não é possível desempilhar.")
        return self._dados.pop()

    def topo(self):
        """Retorna o topo sem remover."""
        if self.esta_vazia():
            return None
        return self._dados[-1]

    def tamanho(self) -> int:
        return len(self._dados)

    def esta_vazia(self) -> bool:
        return len(self._dados) == 0

    def todos(self) -> list:
        return list(reversed(self._dados))   # mostra do mais recente ao mais antigo


#  ALGORITMOS DE ORDENAÇÃO

def bubble_sort(lista: list, chave: str, reverso: bool = False) -> list:
    """
    Bubble Sort — O(n²)
    Percorre repetidamente a lista, trocando elementos adjacentes fora
    de ordem. Simples, didático, e útil para listas pequenas.
    """
    arr = list(lista)    # cópia para não modificar o original
    n = len(arr)
    for i in range(n - 1):
        trocou = False
        for j in range(n - 1 - i):
            a = arr[j][chave]
            b = arr[j + 1][chave]
            # Compara strings de forma case-insensitive
            if isinstance(a, str):
                a, b = a.lower(), b.lower()
            condicao = (a > b) if not reverso else (a < b)
            if condicao:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                trocou = True
        if not trocou:
            break    # otimização: lista já ordenada
    return arr


def merge_sort(lista: list, chave: str, reverso: bool = False) -> list:
    """
    Merge Sort — O(n log n)
    Divide a lista ao meio recursivamente e une as partes ordenadas.
    Eficiente e estável — ideal para listas médias e grandes.
    """
    arr = list(lista)
    if len(arr) <= 1:
        return arr

    meio = len(arr) // 2
    esquerda = merge_sort(arr[:meio], chave, reverso)
    direita = merge_sort(arr[meio:], chave, reverso)
    return _merge(esquerda, direita, chave, reverso)


def _merge(esq: list, dir: list, chave: str, reverso: bool) -> list:
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir):
        a = esq[i][chave]
        b = dir[j][chave]
        if isinstance(a, str):
            a, b = a.lower(), b.lower()
        condicao = (a <= b) if not reverso else (a >= b)
        if condicao:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado

#  NÚCLEO DO SISTEMA

PRIORIDADES = {"alta": 1, "media": 2, "baixa": 3}
STATUS_VALIDOS = ["pendente", "em_progresso", "concluida"]
_proximo_id = 1


def novo_id() -> int:
    global _proximo_id
    _proximo_id += 1
    return _proximo_id - 1


def criar_tarefa(titulo: str, prioridade: str, categoria: str) -> dict:
    """Cria o dicionário que representa uma tarefa."""
    return {
        "id": novo_id(),
        "titulo": titulo,
        "prioridade": prioridade.lower(),
        "prioridade_num": PRIORIDADES.get(prioridade.lower(), 3),
        "categoria": categoria,
        "status": "pendente",
        "criado_em": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"),
    }


class SistemaGerenciador:
    """
    Orquestra as três estruturas de dados e os algoritmos de ordenação.
    - Lista: repositório principal de tarefas
    - Fila: fila de execução / processamento
    - Pilha: histórico de ações (para desfazer)
    """

    def __init__(self):
        self.lista = Lista()
        self.fila = Fila()
        self.pilha = Pilha()
        self.telemetria = Telemetria()

    # ── CRUD de tarefas ────────────────────────────────────────

    def adicionar_tarefa(self, titulo: str, prioridade: str, categoria: str) -> dict:
        def _op():
            t = criar_tarefa(titulo, prioridade, categoria)
            self.lista.adicionar(t)
            self.pilha.empurrar({"acao": "adicionar", "tarefa": dict(t)})
            return t
        return self.telemetria.medir("adicionar_tarefa", _op)

    def remover_tarefa(self, task_id: int) -> bool:
        def _op():
            t = self.lista.buscar_por_id(task_id)
            if t:
                self.pilha.empurrar({"acao": "remover", "tarefa": dict(t)})
                self.lista.remover_por_id(task_id)
                return True
            return False
        return self.telemetria.medir("remover_tarefa", _op)

    def atualizar_status(self, task_id: int, novo_status: str) -> bool:
        def _op():
            t = self.lista.buscar_por_id(task_id)
            if t and novo_status in STATUS_VALIDOS:
                antigo = t["status"]
                self.lista.atualizar(task_id, "status", novo_status)
                self.pilha.empurrar({
                    "acao": "atualizar_status",
                    "task_id": task_id,
                    "de": antigo,
                    "para": novo_status,
                })
                return True
            return False
        return self.telemetria.medir("atualizar_status", _op)

    # ── Fila de processamento ──────────────────────────────────

    def enfileirar_tarefa(self, task_id: int) -> bool:
        def _op():
            t = self.lista.buscar_por_id(task_id)
            if t:
                self.fila.enfileirar(dict(t))
                self.pilha.empurrar({"acao": "enfileirar", "tarefa": dict(t)})
                return True
            return False
        return self.telemetria.medir("enfileirar_tarefa", _op)

    def processar_proxima(self) -> dict | None:
        def _op():
            if self.fila.esta_vazia():
                return None
            t = self.fila.desenfileirar()
            self.lista.atualizar(t["id"], "status", "em_progresso")
            self.pilha.empurrar({"acao": "processar", "tarefa": t})
            return t
        return self.telemetria.medir("processar_proxima", _op)

    # ── Histórico / Desfazer ───────────────────────────────────

    def desfazer(self) -> dict | None:
        def _op():
            if self.pilha.esta_vazia():
                return None
            acao = self.pilha.desempilhar()
            tipo = acao["acao"]
            if tipo == "adicionar":
                self.lista.remover_por_id(acao["tarefa"]["id"])
            elif tipo == "remover":
                self.lista.adicionar(acao["tarefa"])
            elif tipo == "atualizar_status":
                self.lista.atualizar(acao["task_id"], "status", acao["de"])
            elif tipo == "enfileirar":
                # remove da fila se ainda estiver lá
                nova = [x for x in self.fila.todos() if x["id"] != acao["tarefa"]["id"]]
                self.fila._dados = nova
            return acao
        return self.telemetria.medir("desfazer", _op)

    # ── Ordenação ─────────────────────────────────────────────

    def listar_ordenado(self, algoritmo: str = "bubble", chave: str = "prioridade_num",
                         reverso: bool = False) -> list:
        def _op():
            tarefas = self.lista.copiar()
            if algoritmo == "bubble":
                return bubble_sort(tarefas, chave, reverso)
            elif algoritmo == "merge":
                return merge_sort(tarefas, chave, reverso)
            return tarefas
        return self.telemetria.medir(f"ordenar_{algoritmo}", _op)

    # ── Benchmark de ordenação ────────────────────────────────

    def benchmark_ordenacao(self):
        """Gera N tarefas aleatórias e mede Bubble Sort vs Merge Sort."""
        titulos = ["Tarefa", "Bug", "Feature", "Teste", "Deploy", "Review", "Doc"]
        cats = ["dev", "design", "infra", "qa"]
        prios = ["alta", "media", "baixa"]

        for tamanho in [10, 50, 100]:
            temp_lista = Lista()
            for _ in range(tamanho):
                t = criar_tarefa(
                    f"{random.choice(titulos)}_{random.randint(1,999)}",
                    random.choice(prios),
                    random.choice(cats)
                )
                temp_lista.adicionar(t)
            dados = temp_lista.copiar()

            # Bubble Sort
            ini = time.perf_counter()
            bubble_sort(dados, "prioridade_num")
            dur_bubble = (time.perf_counter() - ini) * 1000
            self.telemetria.registros.append({
                "operacao": f"bubble_sort_n{tamanho}",
                "timestamp": datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3],
                "duracao_ms": round(dur_bubble, 4),
                "memoria_kb": 0,
                "uptime_s": round(time.time() - self.telemetria.tempo_inicio, 2),
            })

            # Merge Sort
            ini = time.perf_counter()
            merge_sort(dados, "prioridade_num")
            dur_merge = (time.perf_counter() - ini) * 1000
            self.telemetria.registros.append({
                "operacao": f"merge_sort_n{tamanho}",
                "timestamp": datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3],
                "duracao_ms": round(dur_merge, 4),
                "memoria_kb": 0,
                "uptime_s": round(time.time() - self.telemetria.tempo_inicio, 2),
            })

            print(f"  n={tamanho:<4}  Bubble Sort: {dur_bubble:.4f}ms   Merge Sort: {dur_merge:.4f}ms")

#  INTERFACE DO TERMINAL

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def cor(texto: str, codigo: str) -> str:
    """Aplica cor ANSI ao texto."""
    cores = {
        "vermelho": "\033[91m", "verde": "\033[92m", "amarelo": "\033[93m",
        "azul": "\033[94m", "magenta": "\033[95m", "ciano": "\033[96m",
        "branco": "\033[97m", "negrito": "\033[1m", "reset": "\033[0m",
        "cinza": "\033[90m",
    }
    return f"{cores.get(codigo, '')}{texto}{cores['reset']}"


def exibir_cabecalho():
    print(cor("╔══════════════════════════════════════════════════════════╗", "ciano"))
    print(cor("║", "ciano") + cor("      ✅  GERENCIADOR DE TAREFAS  v1.0              ", "negrito") + cor("║", "ciano"))
    print(cor("║", "ciano") + cor("   Lista · Fila · Pilha · Ordenação · Telemetria    ", "cinza") + cor("║", "ciano"))
    print(cor("╚══════════════════════════════════════════════════════════╝", "ciano"))
    print()


def exibir_tarefa(t: dict, indice: int | None = None):
    cores_prio = {"alta": "vermelho", "media": "amarelo", "baixa": "verde"}
    cores_status = {"pendente": "cinza", "em_progresso": "amarelo", "concluida": "verde"}
    prio_cor = cores_prio.get(t["prioridade"], "branco")
    stat_cor = cores_status.get(t["status"], "branco")

    prefixo = f"[{indice}] " if indice is not None else "  "
    tid = t["id"]
    print(
        f"{prefixo}"
        f"{cor('#' + str(tid), 'ciano')} "
        f"{cor(t['titulo'], 'negrito'):<30} "
        f"Prio: {cor(t['prioridade'].upper(), prio_cor):<18} "
        f"Status: {cor(t['status'], stat_cor):<22} "
        f"Cat: {cor(t['categoria'], 'azul')} "
        f"{cor(t['criado_em'], 'cinza')}"
    )


def exibir_lista(tarefas: list, titulo: str = "TAREFAS"):
    print(cor(f"\n── {titulo} ({'vazia' if not tarefas else len(tarefas)}) ──", "ciano"))
    if not tarefas:
        print("  (lista vazia)")
        return
    for i, t in enumerate(tarefas, 1):
        exibir_tarefa(t, i)


def input_validado(prompt: str, opcoes: list) -> str:
    while True:
        val = input(prompt).strip().lower()
        if val in opcoes:
            return val
        print(cor(f"  ⚠ Opção inválida. Escolha: {opcoes}", "amarelo"))


def pausar():
    input(cor("\n  ↩ Pressione ENTER para continuar...", "cinza"))


def menu_adicionar(sistema: SistemaGerenciador):
    print(cor("\n── ADICIONAR TAREFA ──", "verde"))
    titulo = input("  Título: ").strip()
    if not titulo:
        print(cor("  ⚠ Título não pode ser vazio.", "amarelo"))
        return
    prioridade = input_validado("  Prioridade (alta/media/baixa): ", ["alta", "media", "baixa"])
    categoria = input("  Categoria (ex: dev, design, qa): ").strip() or "geral"
    t = sistema.adicionar_tarefa(titulo, prioridade, categoria)
    print(cor(f"\n  ✅ Tarefa #{t['id']} '{t['titulo']}' adicionada!", "verde"))
    print(cor(f"  ⚡ {sistema.telemetria.resumo_rapido()}", "cinza"))


def menu_remover(sistema: SistemaGerenciador):
    exibir_lista(sistema.lista.todos())
    try:
        task_id = int(input("\n  ID da tarefa a remover (0 para cancelar): "))
    except ValueError:
        return
    if task_id == 0:
        return
    ok = sistema.remover_tarefa(task_id)
    if ok:
        print(cor(f"  🗑 Tarefa #{task_id} removida.", "vermelho"))
    else:
        print(cor("  ⚠ ID não encontrado.", "amarelo"))


def menu_atualizar(sistema: SistemaGerenciador):
    exibir_lista(sistema.lista.todos())
    try:
        task_id = int(input("\n  ID da tarefa (0 para cancelar): "))
    except ValueError:
        return
    if task_id == 0:
        return
    novo = input_validado("  Novo status (pendente/em_progresso/concluida): ",
                          ["pendente", "em_progresso", "concluida"])
    ok = sistema.atualizar_status(task_id, novo)
    if ok:
        print(cor(f"  ✅ Status da tarefa #{task_id} atualizado para '{novo}'.", "verde"))
    else:
        print(cor("  ⚠ ID não encontrado.", "amarelo"))


def menu_fila(sistema: SistemaGerenciador):
    while True:
        print(cor("\n── FILA DE PROCESSAMENTO ──", "amarelo"))
        print(f"  Tarefas na fila: {sistema.fila.tamanho()}")
        print("  [1] Enfileirar tarefa")
        print("  [2] Processar próxima (desenfileirar)")
        print("  [3] Ver fila")
        print("  [0] Voltar")

        op = input("  Opção: ").strip()
        if op == "0":
            break
        elif op == "1":
            exibir_lista(sistema.lista.todos())
            try:
                tid = int(input("  ID para enfileirar: "))
            except ValueError:
                continue
            ok = sistema.enfileirar_tarefa(tid)
            print(cor(f"  ✅ Tarefa #{tid} enfileirada." if ok else "  ⚠ ID não encontrado.", "verde" if ok else "amarelo"))
        elif op == "2":
            t = sistema.processar_proxima()
            if t:
                print(cor(f"\n  ▶ Processando: #{t['id']} '{t['titulo']}'", "verde"))
            else:
                print(cor("  ⚠ Fila vazia!", "amarelo"))
        elif op == "3":
            exibir_lista(sistema.fila.todos(), "FILA (FIFO)")


def menu_historico(sistema: SistemaGerenciador):
    print(cor("\n── HISTÓRICO (PILHA LIFO) ──", "magenta"))
    hist = sistema.pilha.todos()
    if not hist:
        print("  (nenhuma ação registrada)")
    else:
        for i, h in enumerate(hist[:10], 1):
            print(f"  [{i}] {cor(h['acao'], 'magenta')}  →  {h.get('tarefa', h)}")
    print(f"\n  Profundidade da pilha: {sistema.pilha.tamanho()}")
    op = input(cor("\n  Deseja desfazer a última ação? (s/n): ", "amarelo")).strip().lower()
    if op == "s":
        acao = sistema.desfazer()
        if acao:
            print(cor(f"  ↩ Ação '{acao['acao']}' desfeita!", "verde"))
        else:
            print(cor("  ⚠ Nada a desfazer.", "amarelo"))


def menu_ordenacao(sistema: SistemaGerenciador):
    print(cor("\n── ORDENAÇÃO ──", "azul"))
    print("  Chave:  [1] Prioridade  [2] Título  [3] Categoria")
    chaves = {"1": "prioridade_num", "2": "titulo", "3": "categoria"}
    op_chave = input("  Escolha a chave: ").strip()
    chave = chaves.get(op_chave, "prioridade_num")

    print("  Algoritmo:  [1] Bubble Sort  [2] Merge Sort")
    op_algo = input("  Escolha o algoritmo: ").strip()
    algo = "merge" if op_algo == "2" else "bubble"

    rev = input("  Ordem decrescente? (s/n): ").strip().lower() == "s"
    resultado = sistema.listar_ordenado(algo, chave, rev)

    nome_algo = "Bubble Sort O(n²)" if algo == "bubble" else "Merge Sort O(n log n)"
    exibir_lista(resultado, f"ORDENADO POR '{chave.upper()}' via {nome_algo}")
    print(cor(f"  ⚡ {sistema.telemetria.resumo_rapido()}", "cinza"))


def menu_benchmark(sistema: SistemaGerenciador):
    print(cor("\n── BENCHMARK: Bubble Sort vs Merge Sort ──", "ciano"))
    print("  Gerando dados aleatórios para n=10, 50, 100 tarefas...\n")
    sistema.benchmark_ordenacao()
    print(cor("\n  ✅ Benchmark concluído! Veja o painel de telemetria.", "verde"))


def menu_principal(sistema: SistemaGerenciador):
    while True:
        limpar_tela()
        exibir_cabecalho()

        n = sistema.lista.tamanho()
        nf = sistema.fila.tamanho()
        np = sistema.pilha.tamanho()
        print(cor(f"  📋 Tarefas: {n}  |  🔄 Na Fila: {nf}  |  🕘 Histórico: {np}\n", "cinza"))

        print("  " + cor("[1]", "verde") + " Adicionar Tarefa")
        print("  " + cor("[2]", "verde") + " Listar Todas as Tarefas")
        print("  " + cor("[3]", "verde") + " Remover Tarefa")
        print("  " + cor("[4]", "verde") + " Atualizar Status")
        print("  " + cor("[5]", "amarelo") + " Fila de Processamento  (FIFO)")
        print("  " + cor("[6]", "magenta") + " Histórico / Desfazer   (LIFO)")
        print("  " + cor("[7]", "azul") + " Ordenar Tarefas")
        print("  " + cor("[8]", "ciano") + " Benchmark de Ordenação")
        print("  " + cor("[9]", "ciano") + " Painel de Telemetria")
        print("  " + cor("[0]", "vermelho") + " Sair\n")

        op = input(cor("  Opção: ", "negrito")).strip()

        if op == "0":
            print(cor("\n  👋 Encerrando sistema. Até logo!\n", "verde"))
            break
        elif op == "1":
            menu_adicionar(sistema)
            pausar()
        elif op == "2":
            exibir_lista(sistema.lista.todos(), "TODAS AS TAREFAS")
            pausar()
        elif op == "3":
            menu_remover(sistema)
            pausar()
        elif op == "4":
            menu_atualizar(sistema)
            pausar()
        elif op == "5":
            menu_fila(sistema)
        elif op == "6":
            menu_historico(sistema)
            pausar()
        elif op == "7":
            menu_ordenacao(sistema)
            pausar()
        elif op == "8":
            menu_benchmark(sistema)
            pausar()
        elif op == "9":
            sistema.telemetria.exibir_painel()
            pausar()


#  DADOS INICIAIS DE DEMONSTRAÇÃO

def popular_demo(sistema: SistemaGerenciador):
    """Popula o sistema com tarefas de demonstração."""
    tarefas_demo = [
        ("Implementar login com JWT", "alta", "dev"),
        ("Criar tela de dashboard", "alta", "design"),
        ("Escrever testes unitários", "media", "qa"),
        ("Revisar pull request #42", "media", "dev"),
        ("Atualizar documentação API", "baixa", "dev"),
        ("Configurar pipeline CI/CD", "alta", "infra"),
        ("Corrigir bug no relatório", "alta", "dev"),
        ("Reunião de planejamento", "baixa", "gestao"),
    ]
    for titulo, prio, cat in tarefas_demo:
        sistema.adicionar_tarefa(titulo, prio, cat)
    # Enfileira algumas para demonstrar a fila
    for i in [1, 2, 3]:
        sistema.enfileirar_tarefa(i)
    # Atualiza status de uma
    sistema.atualizar_status(4, "em_progresso")


#  PONTO DE ENTRADA

if __name__ == "__main__":
    sistema = SistemaGerenciador()

    print(cor("\n  🔄 Carregando dados de demonstração...", "cinza"))
    popular_demo(sistema)
    time.sleep(0.5)

    menu_principal(sistema)