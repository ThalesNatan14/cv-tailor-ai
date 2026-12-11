import os
import json
from google import genai
from google.genai import types
from google.genai.errors import ServerError, APIError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GENAI_API_KEY")
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=120_000)
)

def carregar_cv_base(caminho_ficheiro: str = "cv_base.json") -> dict:
    with open(caminho_ficheiro, "r", encoding="utf-8") as f:
        return json.load(f)

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=2, min=4, max=30),
    retry=retry_if_exception_type((ServerError, APIError)),
    reraise=True
)
def otimizar_curriculo(desc_vaga: str, cv_base: dict) -> str:
    prompt = f"""Você é um especialista sênior em recrutamento de TI e otimização de currículos para ATS.

Sua tarefa é adaptar o currículo base abaixo para maximizar a compatibilidade com a vaga fornecida.

### REGRAS OBRIGATÓRIAS:
1. Mantenha EXATAMENTE a mesma estrutura JSON do currículo base (mesmas chaves, mesma hierarquia).
2. NÃO invente experiências, projetos, tecnologias ou conquistas que não existam no currículo base.
3. Você PODE e DEVE:
   - Reescrever o "resumo_profissional" de forma mais direcionada à vaga
   - Reordenar os projetos colocando os mais relevantes primeiro
   - Reescrever os "descricao_pontos" dos projetos para destacar habilidades e resultados que batem com a vaga
   - Ajustar a ordem e o destaque das habilidades técnicas
4. Use palavras-chave da vaga de forma natural.
5. Mantenha o tom profissional e em português brasileiro.
6. Retorne APENAS o JSON válido, sem nenhum texto antes ou depois.

### CURRÍCULO BASE:
{json.dumps(cv_base, ensure_ascii=False, indent=2)}

### DESCRIÇÃO DA VAGA:
{desc_vaga}

Agora gere o currículo otimizado:"""

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json")
    )

    return response.text