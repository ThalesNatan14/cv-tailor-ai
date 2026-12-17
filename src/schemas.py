from pydantic import BaseModel, Field

class DadosPessoais(BaseModel):
    nome: str
    localizacao: str
    email: str
    linkedin: str
    github: str
    telefone: str

class Formacao(BaseModel):
    instituicao: str
    curso: str
    status: str
    previsao_formatura: str

class Idioma(BaseModel):
    idioma: str
    nivel: str

class Habilidades(BaseModel):
    linguagens: list[str]
    frontend: list[str]
    backend: list[str]
    banco_de_dados: list[str]
    ferramentas: list[str]
    idiomas: list[Idioma]

class Projeto(BaseModel):
    nome: str
    tecnologias: list[str]
    descricao_pontos: list[str]

class Curriculo(BaseModel):
    dados_pessoais: DadosPessoais
    resumo_profissional: str
    formacao: list[Formacao]
    habilidades: Habilidades
    projetos: list[Projeto] = Field(min_length=1)