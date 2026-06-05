# Orquestrador com AgentCheckout e Temperature Call

## Configuração

### 1. Instalar dependências
```bash
pip install openai python-dotenv
```

### 2. Configurar a chave de API OpenAI
1. Copie o arquivo `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```
2. Adicione sua chave de API OpenAI no arquivo `.env`:
   ```
   OPENAI_API_KEY=sk-...sua-chave-aqui...
   OPENAI_MODEL=gpt-3.5-turbo
   ```

## Uso

### Executar o script temperature_call.py
```bash
python temperature_call.py
```

### Usar o AgentCheckout
O `AgentCheckout` é um agente que orquestra as chamadas com diferentes temperaturas.

## Estrutura do Projeto

- `AgentCheckout.agent.md` - Definição do agente principal
- `temperature_call.py` - Script que executa chamadas com diferentes temperaturas
- `temperature_call.skill.md` - Definição da skill de chamadas
- `.env.example` - Exemplo de configuração
- `.env` - Configuração real (não fazer commit)

## Temperaturas Suportadas

- **0.0** - Respostas determinísticas e previsíveis
- **0.7** - Equilíbrio entre criatividade e consistência
- **1.0** - Respostas criativas e variáveis

