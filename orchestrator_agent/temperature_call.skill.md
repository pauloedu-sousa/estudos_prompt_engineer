---
name: temperature_call
description: Executa uma chamada a um modelo de linguagem com a temperatura especificada.
parameters:
  type: object
  properties:
    prompt:
      type: string
      description: O prompt a ser enviado para o modelo.
    temperature:
      type: number
      format: float
      description: A temperatura a ser usada na chamada (0, 0.7, 1).
  required:
    - prompt
    - temperature

command:
  type: python
  value: |
    from orchestrator_agent.temperature_call import execute_temperature_call
    print(execute_temperature_call(prompt={{prompt}}, temperature={{temperature}}))
---
