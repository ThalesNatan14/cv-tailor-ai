import os
import json
import argparse
from src.services.scraper import extrair_texto_vaga
from src.services.ai_service import otimizar_curriculo, carregar_cv_base
from src.services.pdf_service import gerar_pdf_curriculo
from pathlib import Path

def processar_vaga(url: str, nome_arquivo_pdf: str):
    print(f"1. Extraindo texto da vaga: {url}")
    texto_vaga = extrair_texto_vaga(url)
    print(f"Tamanho: {len(texto_vaga)} caracteres")
    print(texto_vaga[:800])

    if not texto_vaga:
        print("Não foi possível extrair o texto da vaga.")
        return

    print("2. Carregando currículo base")
    cv_base = carregar_cv_base()

    print("3. Otimizando currículo com Gemini...")
    curriculo_otimizado_json = otimizar_curriculo(texto_vaga, cv_base)

    dados_cv = json.loads(curriculo_otimizado_json)

    # Salva também o JSON otimizado (opcional, mas útil)
    nome_arquivo_pdf  = str(Path(nome_arquivo_pdf).with_suffix(".pdf"))
    json_path = str(Path(nome_arquivo_pdf).with_suffix(".json"))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(dados_cv, f, ensure_ascii=False, indent=2)
    print(f"JSON otimizado salvo em: {json_path}")

    print("4. Gerando PDF...")
    gerar_pdf_curriculo(dados_cv, nome_arquivo_pdf)
    print(f"PDF gerado: {nome_arquivo_pdf}")
    print("Processo concluído.")

def main():
    parser = argparse.ArgumentParser(description="CV Tailor AI - Otimiza currículo para uma vaga específica")
    parser.add_argument("url", type=str, help="URL da vaga")
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="curriculo_otimizado.pdf",
        help="Nome do arquivo PDF de saída"
    )

    args = parser.parse_args()
    processar_vaga(args.url, args.output)

if __name__ == "__main__":
    main()