from perception.router import perceive
import pytest

def test_routes_string():
    result = perceive("Olá, agente!")
    assert result["role"] == "user"
    assert result["content"][0]["text"] == "Olá, agente!"


def test_routes_path(tmp_path):
    file = tmp_path / "code.py"
    file.write_text("print('Conteúdo.')", encoding="utf-8")
    result = perceive(file)
    assert "code.py" in result["content"][0]["text"]
    assert "print('Conteúdo.')" in result["content"][0]["text"]


def test_routes_url():
    result = perceive({"url": "https://exemplo.com", "content": "texto da página"})
    assert "[URL: https://exemplo.com]" in result["content"][0]["text"]


def test_routes_tool_result():
    result = perceive({"tool_id": "tool_01", "result": "42"})
    assert result["role"] == "tool"
    assert result["tool_call_id"] == "tool_01"


def test_raises_on_unknown_type():
    with pytest.raises(ValueError, match="não suportado"):
        perceive(12345)