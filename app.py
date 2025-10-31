"""
📚 Cronograma de Estudos - 3 Meses
Aplicação Taipy para gerenciar progresso de estudos
"""

from taipy.gui import Gui, State, notify
import json
import os

# ============================================================================
# CONFIGURAÇÃO E DADOS
# ============================================================================

# Arquivo para persistir dados
DATA_FILE = "progresso_estudos.json"

# Estado inicial dos checkboxes (organizado por categoria)
initial_progress = {
    # Mês 1 - Semana 1
    "git_entendi": False,
    "git_github": False,
    "git_repo": False,
    "git_commit": False,
    "algo_conceito": False,
    "algo_processo": False,
    "algo_exercicio": False,
    "revisao_git_1": False,
    "revisao_algo_1": False,
    
    # Mês 1 - Semana 2
    "py_variaveis": False,
    "py_tipos": False,
    "py_operacoes": False,
    "py_op_arit": False,
    "py_op_log": False,
    "py_op_comp": False,
    "revisao_variaveis": False,
    
    # Mês 1 - Semana 3
    "cond_if": False,
    "cond_operadores": False,
    "cond_analise": False,
    "loop_for": False,
    "loop_while": False,
    "loop_break": False,
    "revisao_mega": False,
    
    # Mês 1 - Semana 4
    "revisao_14_dias": False,
    "projeto1_repo": False,
    "projeto1_funciona": False,
    "projeto1_comentarios": False,
    "projeto1_commits": False,
    "est_lista": False,
    "est_acessar": False,
    "est_dict": False,
    "est_dict_criar": False,
    
    # Mês 2 - Semanas 5-6
    "tupla_conceito": False,
    "tupla_sets": False,
    "tupla_quando_usar": False,
    "revisao_30_dias": False,
    
    # Mês 2 - Semanas 7-8
    "poo_classe": False,
    "poo_objeto": False,
    "poo_criar": False,
    "poo_init": False,
    "poo_metodos": False,
    "poo_funcional": False,
    "revisao_poo": False,
    
    # Mês 3 - Semanas 9-10
    "pep8_entendo": False,
    "pep8_codigo": False,
    "pep8_doc": False,
    "pytest_black": False,
    "pytest_pylint": False,
    "pytest_testes": False,
    
    # Mês 3 - Semana 11
    "db_conceito": False,
    "db_instalado": False,
    "db_sql": False,
    "http_conceito": False,
    "http_get_post": False,
    "http_status": False,
    
    # Mês 3 - Semana 12 (Projetos Finais)
    "projeto2_concluido": False,
    "projeto3_concluido": False,
    "revisao_final": False,
}

# Variáveis de estado
progresso = initial_progress.copy()
pagina_atual = "Home"
total_tarefas = len(initial_progress)
tarefas_concluidas = 0
progresso_percentual = 0

# ============================================================================
# FUNÇÕES DE PERSISTÊNCIA
# ============================================================================

def carregar_progresso():
    """Carrega o progresso salvo do arquivo JSON"""
    global progresso
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                progresso = json.load(f)
        except:
            progresso = initial_progress.copy()
    return progresso

def salvar_progresso():
    """Salva o progresso no arquivo JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(progresso, f, indent=2, ensure_ascii=False)

def calcular_progresso():
    """Calcula o percentual de progresso"""
    global tarefas_concluidas, progresso_percentual
    tarefas_concluidas = sum(1 for v in progresso.values() if v)
    progresso_percentual = round((tarefas_concluidas / total_tarefas) * 100, 1)
    return progresso_percentual

# Carregar dados ao iniciar
progresso = carregar_progresso()
calcular_progresso()

# ============================================================================
# CALLBACKS
# ============================================================================

def on_checkbox_change(state: State):
    """Callback quando qualquer checkbox é alterado"""
    state.progresso = state.progresso  # Atualiza o estado
    calcular_progresso()
    state.tarefas_concluidas = tarefas_concluidas
    state.progresso_percentual = progresso_percentual
    salvar_progresso()
    notify(state, "success", f"Progresso atualizado: {progresso_percentual}%")

def resetar_progresso(state: State):
    """Reseta todo o progresso"""
    global progresso
    progresso = initial_progress.copy()
    state.progresso = progresso
    calcular_progresso()
    state.tarefas_concluidas = 0
    state.progresso_percentual = 0
    salvar_progresso()
    notify(state, "info", "Progresso resetado com sucesso!")

def exportar_progresso(state: State):
    """Exporta o progresso para um arquivo"""
    salvar_progresso()
    notify(state, "success", f"Progresso exportado para {DATA_FILE}!")

# ============================================================================
# PÁGINAS - HOME
# ============================================================================

page_home = """
<|container|
# 📚 Cronograma 3 Meses - Plano de Estudos Autvix

## Com Técnica de Revisão Espaçada (Spaced Repetition)

<|layout|columns=1 1 1|
<|card|
**⏰ Dedicação**  
5 horas/dia
|>

<|card|
**📅 Período**  
3 meses (90 dias)
|>

<|card|
**⚡ Total**  
~450 horas
|>
|>

---

## 📊 Seu Progresso

<|{progresso_percentual}|indicator|min=0|max=100|value={progresso_percentual}|width=100%|>

<|layout|columns=1 1|
<|card|
**✅ Tarefas Concluídas**  
<|{tarefas_concluidas}|text|class=big-number|> / {total_tarefas}
|>

<|card|
**📈 Percentual**  
<|{progresso_percentual}|text|class=big-number|>%
|>
|>

---

## 📋 Sumário Executivo

Este cronograma integra a **Técnica de Revisão Espaçada** ao plano de estudos, revendo o conteúdo em intervalos científicos:

- ✓ **1º dia** após aprender
- ✓ **3º dia**
- ✓ **7º dia**
- ✓ **14º dia**
- ✓ **30º dia**

**Isso garante melhor retenção e fixação do conhecimento na memória de longo prazo.**

---

## 🗓️ Navegue pelos Meses

Use o menu lateral para navegar entre os meses e acompanhar seu progresso!

---

## ⚙️ Ações

<|layout|columns=1 1|
<|button|label=💾 Salvar Progresso|on_action=exportar_progresso|>
<|button|label=🔄 Resetar Tudo|on_action=resetar_progresso|class_name=secondary|>
|>

|>

<style>
.big-number {
    font-size: 3em;
    font-weight: bold;
    color: #4f46e5;
}
</style>
"""

# ============================================================================
# PÁGINAS - MÊS 1
# ============================================================================

page_mes1 = """
<|container|
# 🗓️ MÊS 1: FUNDAMENTOS SÓLIDOS

<|{progresso_percentual}|indicator|min=0|max=100|value={progresso_percentual}|>

---

## 📅 Semana 1: Git & GitHub + Algoritmos

### 📌 Dias 1-2: Git e GitHub
**Tema:** Controle de Versão | **Duração:** 5h

**Checklist:**
- <|{progresso.git_entendi}|toggle|on_change=on_checkbox_change|> Entendi o que é Git
- <|{progresso.git_github}|toggle|on_change=on_checkbox_change|> Entendi o que é GitHub
- <|{progresso.git_repo}|toggle|on_change=on_checkbox_change|> Criei meu primeiro repositório
- <|{progresso.git_commit}|toggle|on_change=on_checkbox_change|> Fiz commit e push

---

### 📌 Dias 3-4: Algoritmos
**Tema:** Lógica e Algoritmos Básicos | **Duração:** 5h

**Checklist:**
- <|{progresso.algo_conceito}|toggle|on_change=on_checkbox_change|> Sei o que é um algoritmo
- <|{progresso.algo_processo}|toggle|on_change=on_checkbox_change|> Consigo descrever processos passo a passo
- <|{progresso.algo_exercicio}|toggle|on_change=on_checkbox_change|> Completei exercício de algoritmo

---

### 🔄 Dia 5: REVISÃO ESPAÇADA - 1º CICLO
**Duração:** 2.5h

**Revisar:**
- <|{progresso.revisao_git_1}|toggle|on_change=on_checkbox_change|> Principais conceitos de Git
- <|{progresso.revisao_algo_1}|toggle|on_change=on_checkbox_change|> Principais conceitos de Algoritmos

---

## 📅 Semana 2: Python Básico - Variáveis & Operadores

### 📌 Dias 8-9: Variáveis e Tipos de Dados
**Tema:** Python Fundações | **Duração:** 5h

**Checklist:**
- <|{progresso.py_variaveis}|toggle|on_change=on_checkbox_change|> Sei criar variáveis em Python
- <|{progresso.py_tipos}|toggle|on_change=on_checkbox_change|> Entendo int, float, string, bool
- <|{progresso.py_operacoes}|toggle|on_change=on_checkbox_change|> Consigo fazer operações básicas

---

### 📌 Dias 10-11: Operadores e Expressões
**Duração:** 5h

**Checklist:**
- <|{progresso.py_op_arit}|toggle|on_change=on_checkbox_change|> Conheço operadores aritméticos
- <|{progresso.py_op_log}|toggle|on_change=on_checkbox_change|> Conheço operadores lógicos
- <|{progresso.py_op_comp}|toggle|on_change=on_checkbox_change|> Conheço operadores de comparação

---

### 🔄 Dia 12: REVISÃO ESPAÇADA - 3º DIA
- <|{progresso.revisao_variaveis}|toggle|on_change=on_checkbox_change|> Revisei variáveis, tipos e operadores

---

## 📅 Semana 3: Lógica de Programação

### 📌 Dias 15-16: Condicionais
**Tema:** Estruturas Condicionais | **Duração:** 5h

**Checklist:**
- <|{progresso.cond_if}|toggle|on_change=on_checkbox_change|> Entendo if/elif/else
- <|{progresso.cond_operadores}|toggle|on_change=on_checkbox_change|> Consigo usar operadores lógicos (and, or, not)
- <|{progresso.cond_analise}|toggle|on_change=on_checkbox_change|> Consigo analisar problemas com condições

---

### 📌 Dias 17-18: Laços de Repetição
**Tema:** Loops (for e while) | **Duração:** 5h

**Checklist:**
- <|{progresso.loop_for}|toggle|on_change=on_checkbox_change|> Entendo loops for
- <|{progresso.loop_while}|toggle|on_change=on_checkbox_change|> Entendo loops while
- <|{progresso.loop_break}|toggle|on_change=on_checkbox_change|> Entendo break e continue

---

### 🔄 Dia 19: REVISÃO ESPAÇADA - 7º DIA (Mega Revisão)
- <|{progresso.revisao_mega}|toggle|on_change=on_checkbox_change|> Revisei TUDO das primeiras 3 semanas

---

## 📅 Semana 4: Consolidação & Estruturas de Dados

### 🔄 Dias 22-23: REVISÃO ESPAÇADA - 14º DIA
- <|{progresso.revisao_14_dias}|toggle|on_change=on_checkbox_change|> Grande Revisão de todo o Mês 1

---

### 📂 Dia 24: PROJETO PRÁTICO 1
**Tema:** Sistema de Notas do Aluno

**Checklist:**
- <|{progresso.projeto1_repo}|toggle|on_change=on_checkbox_change|> Repositório criado e publicado
- <|{progresso.projeto1_funciona}|toggle|on_change=on_checkbox_change|> Programa funciona corretamente
- <|{progresso.projeto1_comentarios}|toggle|on_change=on_checkbox_change|> Código tem comentários
- <|{progresso.projeto1_commits}|toggle|on_change=on_checkbox_change|> Mínimo 2 commits

---

### 📌 Dias 25-28: Estruturas de Dados - Listas & Dicionários
**Duração:** 5h

**Checklist:**
- <|{progresso.est_lista}|toggle|on_change=on_checkbox_change|> Entendo o que é lista
- <|{progresso.est_acessar}|toggle|on_change=on_checkbox_change|> Consigo criar, acessar e modificar listas
- <|{progresso.est_dict}|toggle|on_change=on_checkbox_change|> Entendo o que é dicionário
- <|{progresso.est_dict_criar}|toggle|on_change=on_checkbox_change|> Consigo criar dicionários simples

---

## 📊 Resumo Mês 1

| Semana | Tópico | Horas |
|--------|--------|-------|
| 1 | Git & Algoritmos | 10h |
| 2 | Python Básico | 10h |
| 3 | Lógica (if/for) | 10h |
| 4 | Revisões + Projeto + Estruturas | 10h |
| **Total** | **Mês 1** | **~50h** |

|>
"""

# ============================================================================
# PÁGINAS - MÊS 2
# ============================================================================

page_mes2 = """
<|container|
# 🗓️ MÊS 2: ESTRUTURAS & POO

<|{progresso_percentual}|indicator|min=0|max=100|value={progresso_percentual}|>

---

## 📅 Semanas 5-6: Estruturas de Dados Completas

### 📌 Dias 29-30: Tuplas, Sets e Exercícios
**Tema:** Estruturas Imutáveis | **Duração:** 5h

**Checklist:**
- <|{progresso.tupla_conceito}|toggle|on_change=on_checkbox_change|> Entendo tuplas e por que são imutáveis
- <|{progresso.tupla_sets}|toggle|on_change=on_checkbox_change|> Consigo usar sets
- <|{progresso.tupla_quando_usar}|toggle|on_change=on_checkbox_change|> Sei quando usar cada estrutura

---

### 🔄 Dias 31-32: REVISÃO ESPAÇADA - 30º DIA
**GRANDE REVISÃO TODO MÊS 1**
- <|{progresso.revisao_30_dias}|toggle|on_change=on_checkbox_change|> Revisei todo o Mês 1 (Git, Python, Lógica, Estruturas)

---

## 📅 Semanas 7-8: Programação Orientada a Objetos

### 📌 Dias 36-37: Classes e Objetos
**Tema:** Conceitos Fundamentais de POO | **Duração:** 5h

**Checklist:**
- <|{progresso.poo_classe}|toggle|on_change=on_checkbox_change|> Entendo o que é classe
- <|{progresso.poo_objeto}|toggle|on_change=on_checkbox_change|> Entendo o que é objeto
- <|{progresso.poo_criar}|toggle|on_change=on_checkbox_change|> Consigo criar uma classe simples

---

### 📌 Dias 40-41: Métodos e __init__
**Tema:** Completar POO Básica | **Duração:** 5h

**Checklist:**
- <|{progresso.poo_init}|toggle|on_change=on_checkbox_change|> Entendo __init__ e self
- <|{progresso.poo_metodos}|toggle|on_change=on_checkbox_change|> Consigo criar métodos
- <|{progresso.poo_funcional}|toggle|on_change=on_checkbox_change|> Consigo criar classes funcionais

---

### 🔄 Dia 44: REVISÃO ESPAÇADA - 7º DIA (Mega Revisão POO)
- <|{progresso.revisao_poo}|toggle|on_change=on_checkbox_change|> Revisei Estruturas de Dados e POO completa

---

## 📊 Resumo Mês 2

| Semana | Tópico | Horas |
|--------|--------|-------|
| 5-6 | Estruturas de Dados Completas | 12h |
| 7-8 | POO Básica | 13h |
| **Total** | **Mês 2** | **~50h** |

|>
"""

# ============================================================================
# PÁGINAS - MÊS 3
# ============================================================================

page_mes3 = """
<|container|
# 🗓️ MÊS 3: BOAS PRÁTICAS, BACKEND & CONSOLIDAÇÃO

<|{progresso_percentual}|indicator|min=0|max=100|value={progresso_percentual}|>

---

## 📅 Semanas 9-10: Boas Práticas com Python

### 📌 Dias 45-46: PEP 8 e Docstrings
**Tema:** Código Limpo e Documentação | **Duração:** 5h

**Checklist:**
- <|{progresso.pep8_entendo}|toggle|on_change=on_checkbox_change|> Entendo PEP 8
- <|{progresso.pep8_codigo}|toggle|on_change=on_checkbox_change|> Consigo escrever código limpo
- <|{progresso.pep8_doc}|toggle|on_change=on_checkbox_change|> Sei documentar com docstrings

---

### 📌 Dias 48-49: Black, Pylint e Pytest
**Tema:** Ferramentas de Qualidade | **Duração:** 5h

**Checklist:**
- <|{progresso.pytest_black}|toggle|on_change=on_checkbox_change|> Sei usar Black
- <|{progresso.pytest_pylint}|toggle|on_change=on_checkbox_change|> Sei usar Pylint
- <|{progresso.pytest_testes}|toggle|on_change=on_checkbox_change|> Consigo escrever testes simples

---

## 📅 Semana 11: Backend - Banco de Dados & HTTP

### 📌 Dias 52-53: Banco de Dados Relacionais & MySQL
**Tema:** Persistência de Dados | **Duração:** 5h

**Checklist:**
- <|{progresso.db_conceito}|toggle|on_change=on_checkbox_change|> Entendo bancos de dados relacionais
- <|{progresso.db_instalado}|toggle|on_change=on_checkbox_change|> MySQL está instalado
- <|{progresso.db_sql}|toggle|on_change=on_checkbox_change|> Consigo fazer SELECT, INSERT, UPDATE, DELETE

---

### 📌 Dias 54-55: HTTP e HTTPS
**Tema:** Web e APIs | **Duração:** 5h

**Checklist:**
- <|{progresso.http_conceito}|toggle|on_change=on_checkbox_change|> Entendo HTTP e HTTPS
- <|{progresso.http_get_post}|toggle|on_change=on_checkbox_change|> Consigo fazer GET e POST
- <|{progresso.http_status}|toggle|on_change=on_checkbox_change|> Entendo status codes

---

## 📅 Semana 12: Projetos Finais & Revisão

### 📂 Dias 57-60: PROJETO 2 - CRUD Completo
**Tema:** Sistema Integrado | **Duração:** 10h

**Objetivo:** Integrar TUDO (POO + BD + HTTP + Boas Práticas + Testes)

**Ideias de Projeto:**
- Sistema de Gerenciamento de Tarefas
- Sistema de Biblioteca (livros e empréstimos)
- Sistema de Notas de Alunos
- Sistema de Inventário

- <|{progresso.projeto2_concluido}|toggle|on_change=on_checkbox_change|> Projeto 2 concluído

---

### 📂 Dias 61-65: PROJETO 3 - Aplicação Completa
**Tema:** Sistema Profissional | **Duração:** 12h

**Objetivo:** Criar aplicação completa e pronta para portfólio

**Ideias:**
- Sistema E-commerce (Produtos, Pedidos, Clientes)
- Sistema de Gestão de Projetos
- Aplicação de Blog (Posts, Comentários, Usuários)
- Sistema de RH (Funcionários, Departamentos)

- <|{progresso.projeto3_concluido}|toggle|on_change=on_checkbox_change|> Projeto 3 concluído

---

### 🔄 Dias 66-68: REVISÃO FINAL - TODO CONTEÚDO
**Duração:** 7.5h - Revisar tudo dos 3 meses

- <|{progresso.revisao_final}|toggle|on_change=on_checkbox_change|> Revisei TUDO dos 3 meses

---

## 📊 Resumo Mês 3

| Semana | Tópico | Horas |
|--------|--------|-------|
| 9-10 | Boas Práticas | 15h |
| 11 | Backend (DB + HTTP) | 10h |
| 12 | Projetos + Revisão Final | 20h |
| **Total** | **Mês 3** | **~55h** |

|>
"""

# ============================================================================
# PÁGINAS - RESUMO
# ============================================================================

page_resumo = """
<|container|
# 📊 RESUMO GERAL - 3 MESES

<|{progresso_percentual}|indicator|min=0|max=100|value={progresso_percentual}|>

---

## 📈 Progresso Total

<|layout|columns=1 1|
<|card|
### ✅ Tarefas Concluídas
<|{tarefas_concluidas}|text|class=huge-number|> / {total_tarefas}
|>

<|card|
### 📊 Percentual
<|{progresso_percentual}|text|class=huge-number|>%
|>
|>

---

## 📊 Resumo por Mês

| Mês | Conteúdo | Horas |
|-----|----------|-------|
| **Mês 1** | Git, Algoritmos, Python Básico, Lógica | 50h |
| **Mês 2** | Estruturas de Dados, POO | 50h |
| **Mês 3** | Boas Práticas, BD, HTTP, Projetos | 55h |
| **TOTAL** | **Programa Completo** | **~450h** |

---

## 🧠 Ciclos de Revisão Espaçada

**Padrão de Revisão:**

- 📚 **DIA 1-2:** Aprender novo tópico
- 🔄 **DIA 1 (noite):** Revisão Imediata
- 🔄 **DIA 3:** Praticar problemas
- 🔄 **DIA 7:** Mega Revisão - Integrar tópicos
- 🔄 **DIA 14:** Grande Revisão - Tópico inteiro
- 🔄 **DIA 30:** Revisão Épica - Mês inteiro

---

## 🚀 Ao Final de 3 Meses, Você Saberá:

✅ Git & GitHub (workflow profissional)  
✅ Algoritmos (resolver problemas logicamente)  
✅ Python completo (variáveis até POO)  
✅ Estruturas de Dados (listas, dicts, tuplas, sets)  
✅ POO (classes, objetos, métodos)  
✅ Boas Práticas (código limpo, testável)  
✅ Banco de Dados (MySQL, queries)  
✅ HTTP (requisições e respostas)  
✅ Testes automatizados  
✅ 3 Projetos práticos completos para portfólio  

---

## 📌 Dicas de Sucesso

1. **Disciplina:** Mantenha 5h/dia consistentemente
2. **Revisão:** Não pule as revisões espaçadas - é onde a mágica acontece!
3. **Prática Real:** Cada exercício deve ser em código real, não só teoria
4. **Git:** Faça commit de cada projeto/exercício importante
5. **Anotações:** Use markdown ou papel - ambos funcionam
6. **Descanso:** Durma bem, estudar cansado não ajuda
7. **Comunidade:** Compartilhe progresso, peça ajuda se necessário
8. **Projetos:** São a parte MAIS importante - não pule!

---

## 📞 Próximos Passos

1. ✓ Comece HOJE - Dia 1
2. ✓ Acompanhe seu progresso com os toggles
3. ✓ Crie um repositório Git para sua jornada
4. ✓ Revise regularmente os ciclos de revisão espaçada

---

**💪 Boa sorte! Você consegue! 📚**

*Criado: Outubro 2025 | Última atualização: Outubro 2025*

|>

<style>
.huge-number {
    font-size: 4em;
    font-weight: bold;
    color: #4f46e5;
    text-align: center;
}
</style>
"""

# ============================================================================
# CONFIGURAÇÃO DO GUI
# ============================================================================

# Definir as páginas
pages = {
    "/": page_home,
    "Mes1": page_mes1,
    "Mes2": page_mes2,
    "Mes3": page_mes3,
    "Resumo": page_resumo,
}

# ============================================================================
# EXECUTAR APLICAÇÃO
# ============================================================================

if __name__ == "__main__":
    # Criar a aplicação Taipy
    gui = Gui(pages=pages)
    
    # Configurar tema escuro (opcional)
    gui.run(
        title="📚 Cronograma de Estudos - 3 Meses",
        port=8900,
        dark_mode=False,
        use_reloader=True,
    )

