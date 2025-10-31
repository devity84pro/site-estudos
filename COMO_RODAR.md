# 🚀 Como Rodar a Aplicação Taipy

## 🔧 Pré-requisitos (uma vez só)

### 1. Python 3.8+ instalado

### 2. Criar ambiente virtual (feito ✅)

```bash
python -m venv venv
```

### 3. Instalar dependências (feito ✅)

```powershell
# Ative o ambiente virtual
.\venv\Scripts\Activate.ps1

# Atualize o pip
pip install --upgrade pip

# Instale as dependências na ordem correta
pip install pandas --only-binary :all:
pip install taipy-gui --no-deps
pip install flask flask-cors flask-socketio gevent gevent-websocket markdown charset-normalizer kthread
pip install gitignore-parser python-dotenv twisted tzlocal watchdog
pip install taipy-common==4.0.2 --no-deps
pip install deepdiff toml openpyxl pymongo networkx
```

---

## 🚀 Para Executar (sempre que quiser rodar)

### Opção 1: PowerShell (Recomendado)

```powershell
# 1. Abra o PowerShell na pasta do projeto
cd "C:\Users\AUT-5182\Desktop\site estudos"

# 2. Ative o ambiente virtual
.\venv\Scripts\Activate.ps1

# 3. Execute a aplicação
python app.py
```

### Opção 2: CMD

```cmd
# 1. Navegue até a pasta
cd C:\Users\AUT-5182\Desktop\site estudos

# 2. Ative o ambiente virtual
venv\Scripts\activate.bat

# 3. Execute a aplicação
python app.py
```

---

## 🌐 Acessar no Navegador

Após executar, abra seu navegador em:

```
http://localhost:8900
```

ou

```
http://127.0.0.1:8900
```

---

## 📝 Logs que Você Verá

Quando a aplicação estiver rodando corretamente, você verá:

```
[Taipy][INFO] Application is running in 'debug' mode
[Taipy][INFO] 'allow_unsafe_werkzeug' has been set to True
[Taipy][INFO] * Server starting on http://127.0.0.1:8900
* Serving Flask app 'Taipy'
* Debug mode: on
[Taipy][INFO] * Server reloaded on http://127.0.0.1:8900
```

✅ **Quando ver essas mensagens, a aplicação está rodando!**

---

## 🛑 Para Parar a Aplicação

Pressione `Ctrl + C` no terminal

---

## 📁 Arquivos Importantes

- **`app.py`** - Aplicação principal Taipy
- **`venv/`** - Ambiente virtual (não commitar no Git)
- **`progresso_estudos.json`** - Dados salvos (criado automaticamente)
- **`requirements.txt`** - Lista de dependências
- **`estudos.md`** - Cronograma original em Markdown
- **`index.html`** - Versão HTML estática (alternativa)

---

## 💡 Dicas

✅ **Sempre ative o ambiente virtual** antes de rodar  
✅ **Mantenha o terminal aberto** enquanto usa a aplicação  
✅ **Seu progresso é salvo automaticamente** no arquivo JSON  
✅ **Modo debug está ativado** - a aplicação reinicia automaticamente ao editar o código  

---

## 🆘 Problemas Comuns

### ❌ Porta já em uso

```powershell
# Mude a porta no app.py (linha 692)
port=8900  # Altere para outra porta (ex: 8901, 8080, etc)
```

### ❌ Ambiente não ativa

```powershell
# No PowerShell, execute antes:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### ❌ Módulo não encontrado

```powershell
# Reinstale as dependências:
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
# Execute novamente os comandos de instalação acima
```

### ❌ Erro ao compilar pandas

```powershell
# Use a versão pré-compilada:
pip install pandas --only-binary :all:
```

### ❌ Conflito de versões

```powershell
# As versões podem ter pequenas incompatibilidades, mas a aplicação 
# deve funcionar normalmente. Se houver problemas, reinstale tudo:
pip uninstall taipy taipy-gui taipy-common -y
# Execute novamente a instalação das dependências
```

---

## 📦 Estrutura do Projeto

```
site estudos/
├── app.py                      # Aplicação Taipy
├── estudos.md                  # Cronograma original
├── index.html                  # Versão HTML
├── styles.css                  # Estilos do HTML
├── script.js                   # JavaScript do HTML
├── requirements.txt            # Dependências
├── COMO_RODAR.md              # Este arquivo
├── README_TAIPY.md            # Documentação Taipy
├── venv/                      # Ambiente virtual
└── progresso_estudos.json     # Progresso (gerado automaticamente)
```

---

## ✨ Funcionalidades da Aplicação

- 📊 **Dashboard de progresso** em tempo real
- ✅ **56 checkboxes interativos** organizados por mês/semana
- 💾 **Persistência automática** dos dados em JSON
- 🗂️ **Navegação por páginas** (Home, Mês 1, 2, 3, Resumo)
- 📈 **Indicadores visuais** de progresso percentual
- 🔄 **Função de reset** e exportação manual
- 🎯 **Revisões espaçadas** destacadas

---

**💪 Boa sorte nos estudos! 📚**

*Criado com Taipy - Outubro 2025*
