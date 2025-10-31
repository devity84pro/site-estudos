# 📚 Cronograma de Estudos - Aplicação Taipy

Aplicação web interativa para gerenciar seu cronograma de estudos de 3 meses usando **Taipy**.

## 🚀 Características

- ✅ **Interface web moderna** - Criada com Taipy (Python puro)
- 📊 **Progresso visual** - Indicadores e percentuais em tempo real
- 💾 **Persistência de dados** - Seu progresso é salvo automaticamente
- 🔄 **Checkboxes interativos** - Toggle switches modernos
- 📱 **Responsivo** - Funciona em desktop e mobile
- 🎨 **Interface limpa** - Design moderno e intuitivo

## 📦 Instalação

### 1. Instalar dependências

```bash
pip install taipy
```

Ou use o arquivo requirements.txt:

```bash
pip install -r requirements.txt
```

### 2. Executar a aplicação

```bash
python app.py
```

A aplicação será iniciada em: **http://localhost:5000**

## 📖 Como Usar

### Navegação

Use o **menu lateral** para navegar entre:
- **Home** - Visão geral e progresso total
- **Mês 1** - Fundamentos (Git, Python Básico, Lógica)
- **Mês 2** - Estruturas de Dados e POO
- **Mês 3** - Boas Práticas, Backend e Projetos
- **Resumo** - Visão completa do cronograma

### Marcando Progresso

- Clique nos **toggle switches** para marcar tarefas como concluídas
- O progresso é **salvo automaticamente** em `progresso_estudos.json`
- O indicador de progresso atualiza em tempo real

### Ações

- **💾 Salvar Progresso** - Exporta manualmente o progresso
- **🔄 Resetar Tudo** - Limpa todo o progresso (cuidado!)

## 📂 Arquivos

- `app.py` - Aplicação principal Taipy
- `requirements.txt` - Dependências Python
- `progresso_estudos.json` - Dados de progresso (criado automaticamente)
- `README_TAIPY.md` - Este arquivo

## 🛠️ Tecnologias

- **Python 3.8+**
- **Taipy 3.0+** - Framework para aplicações web em Python

## 📊 Estrutura de Dados

O progresso é armazenado em JSON com chaves específicas para cada tarefa:

```json
{
  "git_entendi": true,
  "git_github": false,
  "py_variaveis": true,
  ...
}
```

## 🎯 Funcionalidades

### ✅ Implementado

- [x] Navegação entre páginas
- [x] Checkboxes interativos (toggles)
- [x] Persistência de dados (JSON)
- [x] Indicador de progresso visual
- [x] Contador de tarefas
- [x] Notificações de sucesso
- [x] Função de reset
- [x] Exportação de dados
- [x] Interface responsiva

### 🔮 Melhorias Futuras (Opcional)

- [ ] Gráfico de progresso por mês
- [ ] Histórico de progresso diário
- [ ] Lembretes de revisão espaçada
- [ ] Exportar para PDF
- [ ] Modo escuro
- [ ] Autenticação de usuários

## 💡 Dicas

1. **Backup regular** - O arquivo `progresso_estudos.json` contém todos os seus dados
2. **Execute diariamente** - Marque seu progresso ao final de cada dia
3. **Revisões** - Não esqueça de marcar as revisões espaçadas!

## 🐛 Resolução de Problemas

### Erro ao instalar Taipy

```bash
# Tente atualizar o pip primeiro
python -m pip install --upgrade pip
pip install taipy
```

### Porta 5000 já em uso

Edite `app.py` e mude a porta:

```python
gui.run(port=8080)  # Mude para outra porta
```

### Progresso não está salvando

Verifique as permissões de escrita no diretório atual.

## 📞 Suporte

Para dúvidas sobre Taipy, consulte:
- [Documentação Taipy](https://docs.taipy.io/)
- [GitHub Taipy](https://github.com/avaiga/taipy)

## 📄 Licença

Este projeto é de código aberto e está disponível para uso pessoal e educacional.

---

**💪 Boa sorte nos estudos! 📚**

*Criado com Taipy - Outubro 2025*

