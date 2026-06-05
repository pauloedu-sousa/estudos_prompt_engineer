# Plano de Desenvolvimento do Orquestrador e AgentCheckout

## Status: ✅ IMPLEMENTADO

## 1. Orquestrador
- ✅ Criar um orquestrador que realize chamadas com diferentes temperaturas: 0, 0.7 e 1.
- **Arquivos:** `main.py` - Orquestrador principal que gerencia toda a interação

## 2. AgentCheckout

### 2.1 Descrição
- ✅ Agente capaz de se comunicar com o usuário e atender às suas demandas.

### 2.2 Habilidades (Skills)
- ✅ **Executar Chamadas com Variação de Temperatura:** Conceder ao AgentCheckout a habilidade de executar chamadas modificando a temperatura (0, 0.7, 1) utilizando a API OpenAI.
- **Arquivo:** `temperature_call.py` - Implementação da skill

### 2.3 Playbook do AgentCheckout
1. ✅ **Saudação:** Cumprimentar o usuário.
2. ✅ **Verificação de Pedido e Preferências:** Conferir se existe um pedido de execução e quais são as preferências do usuário.
3. ✅ **Perguntas ao Usuário (se não houver pedido):**
    - Pergunta 1: Qual é o seu objetivo para esta sessão?
    - Pergunta 2: Você tem alguma preferência específica para as chamadas (e.g., tipo de modelo, parâmetros adicionais)?
4. ✅ **Menu de Opções:** Disponibilizar um menu para o usuário:
    a) Iniciar Chamada
    b) Sair

## 3. Agente de Chamadas
- ✅ Agente responsável por efetivamente fazer as chamadas com as temperaturas especificadas (0, 0.7, 1).
- **Arquivo:** `temperature_call.py` - Integração com a API OpenAI

## Estrutura Final do Projeto

```
orchestrator_agent/
├── main.py                    # Orquestrador principal
├── temperature_call.py        # Implementação da skill de chamadas
├── AgentCheckout.agent.md     # Definição do agente
├── temperature_call.skill.md  # Definição da skill
├── .env.example               # Exemplo de configuração
├── .gitignore                 # Git ignore file
├── requirements.txt           # Dependências Python
└── README.md                  # Documentação
```

## Como Usar

1. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar a chave de API:**
   - Copiar `.env.example` para `.env`
   - Adicionar sua chave de API OpenAI no arquivo `.env`

3. **Executar o orquestrador:**
   ```bash
   python main.py
   ```

## Tecnologias Utilizadas

- Python 3.x
- OpenAI API (gpt-3.5-turbo)
- python-dotenv (para gerenciamento de variáveis de ambiente)