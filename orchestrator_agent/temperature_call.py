
import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# Inicializa o cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def execute_temperature_call(prompt: str, temperature: float):
    """
    Executa uma chamada a um modelo de linguagem (OpenAI) com a temperatura especificada.

    Args:
        prompt (str): O prompt a ser enviado para o modelo.
        temperature (float): A temperatura a ser usada na chamada (0, 0.7, 1).
    
    Returns:
        str: A resposta do modelo.
    """
    try:
        model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        
        print(f"Executando chamada OpenAI com prompt: '{prompt}' e temperatura: {temperature}")
        print(f"Modelo: {model}")
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=500
        )
        
        result = response.choices[0].message.content
        return result
    
    except Exception as e:
        return f"Erro ao executar chamada: {str(e)}"

if __name__ == '__main__':
    # Exemplo de uso da função
    print("=== Teste com temperatura 0.0 ===")
    print(execute_temperature_call("Me conte uma história curta.", 0.0))
    print("\n=== Teste com temperatura 0.7 ===")
    print(execute_temperature_call("Me conte uma história curta.", 0.7))
    print("\n=== Teste com temperatura 1.0 ===")
    print(execute_temperature_call("Me conte uma história curta.", 1.0))
