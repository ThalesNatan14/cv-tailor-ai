# CV Tailor AI 🚀

Ferramenta em Python que personaliza automaticamente o seu currículo para vagas específicas usando **Google Gemini**.

A aplicação extrai a descrição da vaga a partir de uma URL, adapta o currículo base (em JSON) destacando as competências e projetos mais relevantes para a oportunidade, e gera um PDF limpo e **compatível com sistemas ATS** (Applicant Tracking System).

---

## ✨ Funcionalidades

- Extração limpa da descrição da vaga via **Jina AI Reader**
- Otimização inteligente do currículo com **Google Gemini**
- Geração de PDF profissional e ATS-friendly com **ReportLab**
- Salvamento automático do JSON otimizado junto com o PDF
- Interface de linha de comando simples e intuitiva
- Mecanismo de retry automático para maior resiliência

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+**
- **Google Gemini API** – Otimização inteligente do conteúdo
- **Jina AI Reader** – Scraping e conversão de páginas de vagas para Markdown limpo
- **ReportLab** – Geração programática de PDFs estilizados e compatíveis com ATS
- **Tenacity** – Mecanismo de resiliência com retentativas automáticas
- **Argparse** – Interface de linha de comando (CLI)

---

## 📁 Estrutura do Projeto

```text
cv-tailor-ai/
├── .env.example
├── .gitignore
├── cv_base.json              # Currículo base (fonte da verdade)
├── requirements.txt
├── README.md
└── src/
    ├── __init__.py
    ├── main.py               # Ponto de entrada da CLI
    └── services/
        ├── __init__.py
        ├── ai_service.py     # Integração com Gemini + prompt de otimização
        ├── pdf_service.py    # Geração do PDF
        └── scraper.py        # Extração da descrição da vaga

⚙️ Instalação e Configuração
  git clone [https://github.com/ThalesNatan14/cv-tailor-ai.git](https://github.com/ThalesNatan14/cv-tailor-ai.git)
  cd cv-tailor-ai

Criar e ativar o ambiente virtual
  python3 -m venv .venv
  source .venv/bin/activate          # Linux / macOS
  # .venv\Scripts\activate           # Windows

Instalar as dependências
  pip install -r requirements.txt

Configurar as variáveis de ambiente
  cp .env.example .env
  GENAI_API_KEY=sua_chave_aqui

🚀 Como Usar
  python -m src.main --help

Execução padrão
  python -m src.main "[https://url-da-vaga.com](https://url-da-vaga.com)"

Definir nome personalizado para o PDF
  python -m src.main "[https://url-da-vaga.com](https://url-da-vaga.com)" -o curriculo_empresa_x.pdf

Estrutura do Currículo Base (cv_base.json)
  {
  "dados_pessoais": {
    "nome": "Seu Nome Completo",
    "localizacao": "Sua Cidade, Estado",
    "email": "seu.email@exemplo.com",
    "linkedin": "[https://linkedin.com/in/seu-perfil](https://linkedin.com/in/seu-perfil)",
    "github": "[https://github.com/seu-usuario](https://github.com/seu-usuario)"
  },
  "resumo_profissional": "Resumo geral das suas qualificações...",
  "formacao": [
    {
      "instituicao": "Nome da Instituição",
      "curso": "Nome do Curso",
      "status": "Em andamento / Concluído",
      "previsao_formatura": "MM/AAAA"
    }
  ],
  "habilidades": {
    "linguagens": ["Python", "TypeScript", "Java"],
    "banco_de_dados": ["SQL", "MySQL"],
    "frameworks_e_libs": ["NestJS", "React"],
    "ferramentas": ["Docker", "Git", "Linux"],
    "idiomas": [
      {
        "idioma": "Português",
        "nivel": "Nativo"
      },
      {
        "idioma": "Inglês",
        "nivel": "Intermediário"
      }
    ]
  },
  "projetos": [
    {
      "nome": "Nome do Projeto",
      "tecnologias": ["Tecnologia 1", "Tecnologia 2"],
      "descricao_pontos": [
        "Descrição de conquista ou funcionalidade 1",
        "Descrição de conquista ou funcionalidade 2"
      ]
    }
  ]
}

📝 Licença
Este projeto está sob a licença MIT.
