from pathlib import Path

class Adapter:
    @staticmethod
    def perceive_text(text: str) -> dict:
        """Convete string simples para bloco de mensagens."""
        return {
            "role": "user",
            "content": [{"type": "text", "text": text}]
        }
    
    @staticmethod
    def perceive_file(path: Path) -> dict:
        """Lê arquivo de texto e transforma em mensagem."""
        content = path.read_text(encoding="utf-8")
        return {
            "role": "user",
            "content": [{"type": "text", "text": f"[Arquivo: {path.name}]\n\n{content}"}]
        }
    
    @staticmethod
    def perceive_url(url: str, content: str) -> dict:
        """Recebe URL + conteúdo já buscado e formata."""
        return {
            "role": "user",
            "content": [{"type": "text", "text": f"[URL: {url}]\n\n{content}"}]
        }
    
    @staticmethod
    def perceive_tool_result(tool_id: str, result: str) -> dict:
        """Formata o resultado de uma ferramenta para o histórico."""
        return {
            "role": "tool",
            "tool_call_id": tool_id,
            "content": result
        }