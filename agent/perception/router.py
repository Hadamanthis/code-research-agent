from pathlib import Path
from perception.adapters import Adapter

_adapter = Adapter()

def perceive(_input: str | Path | dict) -> dict:
    """
    Detecta o tipo da entrada e despacha para o adaptador correto.

    Tipos suportados:
        str -> perceive_text
        Path -> perceive_file
        dict com 'url' e 'content' -> perceive url
        dict com 'tool_id' e 'result' -> perceive_tool_result
    """

    if isinstance(_input, str):
        return _adapter.perceive_text(_input)
    
    if isinstance(_input, Path):
        return _adapter.perceive_file(_input)
    
    if isinstance(_input, dict):
        if "url" in _input and "content" in _input:
            return _adapter.perceive_url(_input["url"], _input["content"])
        
        if "tool_id" in _input and "result" in _input:
            return _adapter.perceive_tool_result(_input["tool_id"], _input["result"])
        
    raise ValueError(f"Tipo de entrada não suportado: {type(_input)} - valor: {_input!r}")