from perception.adapters import Adapter
import pytest

@pytest.fixture
def adapter():
    return Adapter()

def test_perceive_text(adapter):
    result = adapter.perceive_text("Olá, agente!")
    assert result["role"] == "user"
    assert result["content"][0]["text"] == "Olá, agente!"

def test_perceive_file(adapter, tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("conteúdo teste.", encoding="utf-8")
    resultado = adapter.perceive_file(file)
    assert "conteúdo teste." in resultado["content"][0]["text"]

def test_perceive_url(adapter):
    result = adapter.perceive_url("https://exemplo.com", "conteúdo da página.")
    assert "[URL: https://exemplo.com]" in result["content"][0]["text"]
    assert "conteúdo da página." in result["content"][0]["text"]

def test_perceive_tool_result(adapter):
    result = adapter.perceive_tool_result("tool_01", "resultado ok")
    assert result["role"] == "tool"
    assert result["tool_call_id"] == "tool_01"
    assert result["content"] == "resultado ok"