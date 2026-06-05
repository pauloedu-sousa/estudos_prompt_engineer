#!/usr/bin/env python3
"""
Orquestrador principal do AgentCheckout
Gerencia a interação com o usuário e executa chamadas com diferentes temperaturas
"""

import os
from dotenv import load_dotenv
from temperature_call import execute_temperature_call

# Carrega variáveis de ambiente
load_dotenv()

def print_header(title: str):
    """Imprime um cabeçalho formatado"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60 + "\n")

def greet_user():
    """Saudação inicial do AgentCheckout"""
    print_header("Bem-vindo ao AgentCheckout")
    print("Olá! Eu sou o AgentCheckout.")
    print("Estou aqui para ajudá-lo com suas demandas.")
    print("\nAntes de começarmos, preciso verificar se há um pedido de execução")
    print("e quais são suas preferências.\n")

def get_user_preferences():
    """Coleta preferências do usuário"""
    print("Por favor, responda as seguintes perguntas:\n")
    
    objective = input("1. Qual é o seu objetivo para esta sessão? ")
    preferences = input("2. Você tem alguma preferência específica para as chamadas? ")
    
    return objective, preferences

def show_menu():
    """Exibe o menu de opções"""
    print("\n" + "-"*60)
    print("Menu de Opções:")
    print("-"*60)
    print("a) Iniciar Chamada")
    print("b) Sair")
    print("-"*60 + "\n")

def get_call_parameters():
    """Coleta parâmetros para a chamada"""
    print("\nDigite os parâmetros da chamada:\n")
    
    prompt = input("Prompt: ").strip()
    if not prompt:
        prompt = "Me conte uma história curta."
    
    print("\nTemperatura (0.0 = determinístico, 0.7 = balanceado, 1.0 = criativo):")
    temp_options = {
        "1": 0.0,
        "2": 0.7,
        "3": 1.0
    }
    
    while True:
        print("1) 0.0")
        print("2) 0.7")
        print("3) 1.0")
        choice = input("Escolha (1-3): ").strip()
        
        if choice in temp_options:
            temperature = temp_options[choice]
            break
        else:
            print("Opção inválida. Tente novamente.\n")
    
    return prompt, temperature

def execute_call(prompt: str, temperature: float):
    """Executa uma chamada com os parâmetros especificados"""
    print_header(f"Executando Chamada com Temperatura {temperature}")
    
    # Verifica se a chave de API está configurada
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  AVISO: OPENAI_API_KEY não está configurada no arquivo .env")
        print("Por favor, configure sua chave de API OpenAI no arquivo .env")
        return
    
    print(f"Prompt: {prompt}\n")
    
    result = execute_temperature_call(prompt, temperature)
    
    print("\nResposta do Modelo:")
    print("-"*60)
    print(result)
    print("-"*60 + "\n")

def main():
    """Função principal que orquestra todo o fluxo"""
    greet_user()
    
    # Coleta preferências do usuário
    objective, preferences = get_user_preferences()
    
    print(f"\nObjetivo: {objective}")
    print(f"Preferências: {preferences}\n")
    
    # Loop principal
    while True:
        show_menu()
        choice = input("Escolha uma opção (a/b): ").strip().lower()
        
        if choice == 'a':
            prompt, temperature = get_call_parameters()
            execute_call(prompt, temperature)
        
        elif choice == 'b':
            print("Obrigado por usar o AgentCheckout. Até logo!\n")
            break
        
        else:
            print("Opção inválida. Tente novamente.\n")

if __name__ == "__main__":
    main()
