import os
import json
from google import genai
from google.genai import types
from google.genai.errors import ServerError, APIError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception
from dotenv import load_dotenv
from src.schemas import Curriculo

load_dotenv()

api_key = os.getenv("GENAI_API_KEY")
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=300_000)
)

def carregar_cv_base(caminho_ficheiro: str = "cv_base.json") -> dict:
    with open(caminho_ficheiro, "r", encoding="utf-8") as f:
        return json.load(f)
def deve_tentar_de_novo(erro):
    return isinstance(erro, APIError) and erro.code in (429, 500, 502, 503, 504)

def avisar_retry(estado):
    erro = estado.outcome.exception()
    print(f" Tentativa {estado.attempt_number} falhou: {erro}")
    print(f" Tentando de novo em {estado.next_action.sleep:.0f}s...", flush=True)

@retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=2, min=4, max=30),
        retry=retry_if_exception(deve_tentar_de_novo),
        before_sleep=avisar_retry,
        reraise=True
)

def otimizar_curriculo(desc_vaga: str, cv_base: dict) -> str:
    prompt = f"""Você é um especialista sênior em recrutamento de TI e otimização de currículos para sistemas ATS (Applicant Tracking Systems).

Sua única tarefa é adaptar o currículo base abaixo para maximizar a pontuação de match com a vaga fornecida.

### REGRAS OBRIGATÓRIAS (não quebre nenhuma):

1. Mantenha EXATAMENTE a mesma estrutura JSON (mesmas chaves e hierarquia).
2. NUNCA invente experiências, projetos, tecnologias, resultados ou conquistas que não existam no currículo base.
3. Você PODE e DEVE:
   - Reescrever o "resumo_profissional" de forma mais direcionada e impactante para a vaga
   - Reordenar os projetos colocando os mais relevantes primeiro
   - Reescrever os "descricao_pontos" dos projetos para destacar as skills e resultados que mais batem com a vaga (usando linguagem da descrição da vaga)
   - Ajustar a ordem das habilidades técnicas, colocando as mais importantes da vaga no início de cada lista
4. Use as palavras-chave da vaga de forma natural e contextualizada.
5. Mantenha o tom profissional, objetivo e em português brasileiro.
6. Retorne APENAS o JSON válido. Sem texto antes, depois ou explicações.

### CURRÍCULO BASE:
{json.dumps(cv_base, ensure_ascii=False, indent=2)}

### DESCRIÇÃO DA VAGA:
{desc_vaga}

Gere agora o currículo otimizado:"""

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Curriculo,
            thinking_config=types.ThinkingConfig(thinking_level="low"),)
    )

    Curriculo.model_validate_json(response.text)
    return response.text